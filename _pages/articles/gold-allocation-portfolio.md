---
title: "How Much Gold in a Portfolio? Less Risk, Uncertain Return"
seo_title: "How Much Gold in a Portfolio? 0% to 20% Tested, 1971 to 2025"
date: 2038-02-02 15:00:00 +0100
last_modified_at: 2038-02-02
permalink: /articles/gold-allocation-portfolio
excerpt: "From 1971 to 2025 a fifth in gold made a US portfolio of shares and bonds calmer and cut its worst fall by about a third, with about the same return. Whether gold added to the return depended on when you started."
description: "How much gold in a portfolio? 0% to 20% tested on a US 60/40 portfolio, 1971 to 2025: gold lowered the risk in every decade, but whether it added return depended on its price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Gold pays no interest or dividend, and it swings more than shares. Yet it is often said that a small slice of it makes a portfolio safer. I wanted to know how large that slice can be, and what it costs."
key_points:
  - "From 1971 to 2025 a fifth in gold made a US portfolio of 60% shares and 40% bonds calmer and cut its worst fall by about a third, with about the same return."
  - "With a tenth in gold the portfolio was calmer over every ten years since 1971, but it earned more in fewer than half of them."
  - "Started at the gold peak of 1980, a fifth in gold still made the portfolio calmer, but it lowered the return by about one percentage point a year."
cover:
  image: /assets/images/articles/gold-allocation-portfolio/cover.jpg
  alt: "Black and white photograph of a vault at the San Francisco Mint with whitewashed brick walls and a wooden floor, and long rows of shelves stacked with unrefined metal bars."
  credit: "Photograph of crude bars, US Mint, San Francisco, about 1935, US National Archives, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Photograph_of_crude_bars_-_NARA_-_296608.jpg"
  position: "50% 60%"
  creator: "U.S. Mint, San Francisco"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1980 gold averaged $675 an ounce. After US inflation it took until early 2025, 45 years later, before a month's average was higher again.

So how much gold belongs in a portfolio of shares and bonds? I looked at the classic 60/40 portfolio, 60% in US shares and 40% in US government bonds, and moved part of it into gold. From 1971 to 2025 a tenth to a fifth in gold made the portfolio calmer and left its return about where it was, at roughly 5.5% a year after inflation. The lower risk held in every decade. The return didn't, and gold added to it in some decades and took from it in others, depending on what its price did.

This matters for anyone who sets a long-term allocation, because a weight is chosen for decades and gold's price can go nowhere for most of one. I use Robert Shiller's US stock and bond data and the World Bank's monthly gold price, from September 1971, just after the United States stopped exchanging dollars for gold, to December 2025. What gold did in [stock market crashes](/articles/gold-stock-market-crashes) and how it [moved with shares](/articles/gold-stock-correlation) are questions of their own.

## A Fifth in Gold Lowered the Risk and Kept the Return

The textbook reason to hold gold is diversification: an asset that moves on its own lowers the risk of a portfolio, even when it is risky by itself. Jeffrey Jaffe made that case for pension funds and other institutions in 1989, in [Gold and Gold Stocks as Investments for Institutional Portfolios](https://rpc.cfainstitute.org/research/financial-analysts-journal/1989/gold-and-gold-stocks-as-investments-for-institutional-portfolios){:target="_blank"}. In his tests "the addition of gold in each case increases average return while reducing standard deviation".

I measure risk in two ways. Volatility is the usual size of the swings in a year, and the worst fall is the largest drop from a high to a later low. Each step up to a fifth in gold made the swings smaller, and up to 15% the worst fall too:

{% capture code_mix %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US shares, ten-year bonds and consumer prices from Robert Shiller, gold from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
gold = economics.get_commodity_prices(commodity="Gold", rounding=None)["Gold"].astype(float)

prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change()

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "gold": gold.pct_change(), "inflation": prices.pct_change()})
returns = returns.loc["1971-09":"2025-12"]


def portfolio(share_in_gold):
    """60/40 with a share in gold taken from both, restored every month, after inflation."""
    mix = (1 - share_in_gold) * (0.6 * returns["shares"] + 0.4 * returns["bonds"]) + share_in_gold * returns["gold"]
    return (1 + mix) / (1 + returns["inflation"]) - 1


def worst_fall(r):
    wealth = (1 + r).cumprod()
    return (wealth / wealth.cummax() - 1).min()


mixes = pd.DataFrame({f"{g:.0%} gold": portfolio(g) for g in (0, 0.05, 0.10, 0.15, 0.20, 0.30, 1.0)})
table = pd.DataFrame({
    "Return": (1 + mixes).prod() ** (12 / len(mixes)) - 1,
    "Volatility": mixes.std() * 12**0.5,
    "Worst fall": mixes.apply(worst_fall),
})
correlation = returns[["shares", "bonds", "gold"]].corr()
```
{% endcapture %}
{% include ft-chart.html id="gal-mix" src="/assets/data/article-charts.json" label="Return, volatility and worst fall after inflation of a US 60/40 portfolio with 0% to 20% in gold, September 1971 to December 2025" code=code_mix mcp="Using Robert Shiller's US stock market data and the World Bank commodity prices, what were the real total return price, the long interest rate, the consumer price index and the price of gold in December of every year from 1971 to 2025?" %}

**With a fifth in gold the portfolio swung about a tenth less and its worst fall was about a third smaller, while the return stayed about the same.** This is what diversification predicts. From month to month shares, bonds and gold moved almost independently of each other, so gold's large swings mostly cancelled against those of the rest.

There is a limit to it, though. Gold on its own swung about twice as much as the 60/40 portfolio, and with 30% in gold the swings rose again. Beyond about a fifth, the extra gold added its own risk instead of spreading the risk that was already there.

## A Tenth in Gold Lowered the Risk in Every Decade

A result over 54 years can hide long stretches that went the other way. Measured over every ten years, the portfolio with a tenth in gold was calmer each time:

{% capture code_risk %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
gold = economics.get_commodity_prices(commodity="Gold", rounding=None)["Gold"].astype(float)

prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change()
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "gold": gold.pct_change(), "inflation": prices.pct_change()})
returns = returns.loc["1971-09":"2025-12"]


def portfolio(share_in_gold):
    """60/40 with a share in gold taken from both, restored every month, after inflation."""
    mix = (1 - share_in_gold) * (0.6 * returns["shares"] + 0.4 * returns["bonds"]) + share_in_gold * returns["gold"]
    return (1 + mix) / (1 + returns["inflation"]) - 1


mixes = pd.DataFrame({"60/40": portfolio(0), "10% gold": portfolio(0.10), "20% gold": portfolio(0.20)})

# volatility over the past ten years, and how often the gold mixes were calmer or earned more
ten_years = (mixes.rolling(120).std() * 12**0.5).dropna()
calmer = (ten_years[["10% gold", "20% gold"]].lt(ten_years["60/40"], axis=0)).mean()
ten_year_growth = (1 + mixes).rolling(120).apply(lambda x: x.prod()).dropna()
earned_more = (ten_year_growth[["10% gold", "20% gold"]].gt(ten_year_growth["60/40"], axis=0)).mean()
```
{% endcapture %}
{% include ft-chart.html id="gal-risk" src="/assets/data/article-charts.json" label="Ten-year volatility after inflation of a US 60/40 portfolio with 0%, 10% and 20% in gold, August 1981 to December 2025" code=code_risk mcp="Using Robert Shiller's US stock market data and the World Bank commodity prices, what were the real total return price, the long interest rate, the consumer price index and the price of gold at the end of every quarter from September 1971 to December 2025?" %}

**With a tenth in gold the portfolio swung less than 60/40 over every ten-year span since 1971.** With a fifth it did so in most of them. The exceptions were the spans that held both gold's climb to its peak of 1980, when inflation was near its high and the Soviet Union had just invaded Afghanistan, and its fall in the years after.

The return was far less steady. Over the same ten-year spans, a tenth in gold earned more than 60/40 in only about two in five of them. The lower risk was the part of the result you could count on, and the return depended on the price of gold.

## Whether Gold Added Return Depended on the Decade

Gold's price after inflation ran in long waves. It rose about eightfold in the 1970s, as inflation climbed and the dollar lost its link to gold. Then it fell for two decades, while inflation came down, and by 2001 it had lost more than four fifths of its value after inflation. From there it rose again. The portfolio followed those waves:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
gold = economics.get_commodity_prices(commodity="Gold", rounding=None)["Gold"].astype(float)

prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change()
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "gold": gold.pct_change(), "inflation": prices.pct_change()})
returns = returns.loc["1971-09":"2025-12"]


def portfolio(share_in_gold):
    """60/40 with a share in gold taken from both, restored every month, after inflation."""
    mix = (1 - share_in_gold) * (0.6 * returns["shares"] + 0.4 * returns["bonds"]) + share_in_gold * returns["gold"]
    return (1 + mix) / (1 + returns["inflation"]) - 1


def per_year(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


mixes = pd.DataFrame({"60/40": portfolio(0), "10% gold": portfolio(0.10), "20% gold": portfolio(0.20)})
decades = {
    "1970s": ("1971-09", "1979-12"), "1980s": ("1980-01", "1989-12"), "1990s": ("1990-01", "1999-12"),
    "2000s": ("2000-01", "2009-12"), "2010s": ("2010-01", "2019-12"), "2020s": ("2020-01", "2025-12"),
}
by_decade = pd.DataFrame({name: mixes.loc[a:z].apply(per_year) for name, (a, z) in decades.items()}).T

# the gold price after US inflation, August 1971 = 100
real_gold = (gold / prices).loc["1971-08":"2025-12"]
real_gold = real_gold / real_gold.loc["1971-08"] * 100

# the share from 0% to 30% that returned the most over each ten-year span, with hindsight
growth = pd.DataFrame({g: (1 + portfolio(g)).rolling(120).apply(lambda x: x.prod()) for g in (0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30)})
best_share = growth.dropna().idxmax(axis=1).value_counts(normalize=True).sort_index()
```
{% endcapture %}
{% include ft-chart.html id="gal-decades" src="/assets/data/article-charts.json" label="Return per decade after inflation of a US 60/40 portfolio with 0%, 10% and 20% in gold, and the gold price after inflation, September 1971 to December 2025" code=code_decades mcp="Using the World Bank commodity prices and Robert Shiller's US stock market data, what were the price of gold and the US consumer price index in January of every year from 1971 to 2025?" %}

**With a fifth in gold the portfolio did better in three of the six decades and worse in the other three.** In the 1970s it turned a small loss after inflation into a small gain. In the 1990s, when shares and bonds did very well and gold fell, it cost the portfolio more than 3 percentage points a year.

Looking back over every ten years, the share in gold that would have earned the most was nearly always none at all or the most I tested, and rarely anything in between. Which of the two it was depended on where in gold's waves those ten years fell, and nobody knew that at the start.

## Where It Misleads: The Start Date and Where the Gold Comes From

The headline result depends on starting in 1971, at the bottom of gold's first wave. Started in February 1980, just after the peak, a fifth in gold lowered the return by about one percentage point a year, even though the portfolio was still calmer. An investor who followed Jaffe's paper from the spring of 1989 had the same experience. The gold made the portfolio calmer, as he found, but the higher return he also found didn't come back.

The second check is where the gold comes from. Taking it only from shares makes the portfolio calmer and lowers its return, simply because it holds fewer shares, and taking it only from bonds raises the return:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
gold = economics.get_commodity_prices(commodity="Gold", rounding=None)["Gold"].astype(float)

prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
shares = (shiller["Real Total Return Price"] * prices).pct_change()
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({"shares": shares, "bonds": bonds, "gold": gold.pct_change(), "inflation": prices.pct_change()})
returns = returns.loc["1971-09":"2025-12"]


def portfolio(in_shares, in_bonds, in_gold, cost=0.0):
    """A mix restored every month, after inflation, with a yearly cost on the gold."""
    mix = in_shares * returns["shares"] + in_bonds * returns["bonds"] + in_gold * (returns["gold"] - cost / 12)
    return (1 + mix) / (1 + returns["inflation"]) - 1


def per_year(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


# a tenth in gold, taken from shares, from bonds or from both
funding = {
    "60/40 without gold": portfolio(0.60, 0.40, 0),
    "From shares": portfolio(0.50, 0.40, 0.10),
    "From both": portfolio(0.54, 0.36, 0.10),
    "From bonds": portfolio(0.60, 0.30, 0.10),
}
funding = pd.DataFrame({name: {"Return": per_year(r), "Volatility": r.std() * 12**0.5} for name, r in funding.items()}).T

# the return from three start dates: 1971, after the 1980 peak and after Jaffe's paper of 1989
mixes = pd.DataFrame({"60/40": portfolio(0.60, 0.40, 0), "10% gold": portfolio(0.54, 0.36, 0.10), "20% gold": portfolio(0.48, 0.32, 0.20)})
starts = pd.DataFrame({name: mixes.loc[start:].apply(per_year) for name, start in (("From 1971", "1971-09"), ("From 1980", "1980-02"), ("From 1989", "1989-04"))}).T

# calendar years, and a cost of 0.4% a year on the gold
calendar_years = (1 + mixes.loc["1972":]).groupby(mixes.loc["1972":].index.year).prod() - 1
swings_per_year, worst_year = calendar_years.std(), calendar_years.min()
after_costs = per_year(portfolio(0.48, 0.32, 0.20, cost=0.004))
```
{% endcapture %}
{% include ft-chart.html id="gal-checks" src="/assets/data/article-charts.json" label="Return and volatility after inflation of a US 60/40 portfolio with a tenth in gold taken from shares, bonds or both, the return by start date and the volatility of calendar years, 1971 to 2025" code=code_checks mcp="Using Robert Shiller's US stock market data and the World Bank commodity prices, what were the real total return price, the long interest rate, the consumer price index and the price of gold in February 1980, April 1989 and December 2025?" %}

**Gold taken from bonds raised the return, but it kept almost all the risk of 60/40, because the portfolio still held 60% in shares.** That says more about the mix of shares and bonds than about gold. So everywhere else in this article I take the gold from both, in the same 60 to 40 ratio, which keeps that mix the same.

Monthly figures could also flatter the result, because the World Bank's gold price is an average over each month, which smooths it. Over calendar years the result held up: with a fifth in gold the yearly returns swung about a fifth less than those of 60/40. A cost of 0.4% a year for storing and insuring the gold hardly changed the return.

## What This Means for a Long-Term Allocation

Gold did what diversification says it should. A tenth of it made the portfolio calmer over every ten years and over whole years. Whether it added to the return depended on when you held it. Gold pays no income, so all it adds to the return comes from changes in its price, and in these data that price went one way for ten or twenty years and then the other way.

I would size a gold allocation on the risk it takes out and assume it adds little to the return. In these data a tenth to a fifth lowered the swings and the worst fall, and more than a fifth started to add risk again. Expecting a higher return from gold is a bet on its price, and the years after 1980 show how long such a bet can be wrong. It is also worth checking where the gold comes from, because a slice taken only from shares or only from bonds changes the mix of shares and bonds, and in these data that moved the return more than the gold did.

### Data and method

**Source:** monthly US share prices with dividends, ten-year US government bond yields and consumer prices from [Robert Shiller's US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, and the monthly gold price of the World Bank's [Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}, from September 1971 to December 2025.

**How the series is built:** shares are the S&P 500 and its predecessors with dividends reinvested. Bonds are a ten-year US government bond bought at par every month at last month's yield and sold a month later at the new yield. Gold is the price in US dollars per troy ounce, an average over each month, published in whole dollars.

**What I did to it:** each portfolio holds shares and bonds in a ratio of 60 to 40 with a share in gold taken from both, unless the chart says otherwise, and goes back to its weights every month. Returns are after US consumer price inflation. Volatility is the standard deviation of monthly returns times the square root of twelve, and the worst fall is the largest drop from a high to a later low. The ten-year spans move forward one month at a time. The cost check takes 0.4% a year off the gold.

**Limits:** returns are before costs and taxes, except for the cost check on gold. Shiller's prices and yields and the World Bank's gold price are monthly averages, which smooth the swings, so the calendar-year check matters. Rounding gold to whole dollars adds a little noise to its monthly returns in the early 1970s, when the price was around $40. Restoring the weights every month is more often than most funds rebalance. The data covers one investor in dollars, and in other currencies gold's price moved differently.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [Shiller data](/projects/financetoolkit/docs/economics/shiller-stock-market-data) and the [World Bank commodity prices](/projects/financetoolkit/docs/economics/commodity-prices) used here. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Jeffrey F. Jaffe, [Gold and Gold Stocks as Investments for Institutional Portfolios](https://rpc.cfainstitute.org/research/financial-analysts-journal/1989/gold-and-gold-stocks-as-investments-for-institutional-portfolios){:target="_blank"} (Financial Analysts Journal, 1989). Claude B. Erb and Campbell R. Harvey, [The Golden Dilemma](https://people.duke.edu/~charvey/Research/Published_Papers/P113_The_golden_dilemma.pdf){:target="_blank"} (Financial Analysts Journal, 2013).

{% include ft-charts-script.html %}
