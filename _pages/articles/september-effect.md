---
title: "The September Effect"
seo_title: "September Effect in Stocks: Tested From 1871 to 2025"
date: 2036-12-23 15:00:00 +0100
last_modified_at: 2036-12-23
permalink: /articles/september-effect
excerpt: "From 1928 to 2025 the S&P 500 fell 1.1% in the average September and rose 0.8% in the average other month. Before 1928 September showed no weakness, and against cash its losses could simply be chance."
description: "The September effect tested from 1871 to 2025: the S&P 500's weakest month since 1928 and in most markets, absent before 1928, and too small against cash to trade on."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "September has a name as the worst month for stocks. In the S&P 500 since 1928 it has earned that name, and most other markets agree. The longer history and a comparison with cash tell a more modest story."
key_points:
  - "From 1928 to 2025 the S&P 500 fell 1.1% in the average September and rose 0.8% in the average other month, a gap too large to be chance."
  - "From 2000 to 2025 September was below the average month in 12 of 13 stock markets, but these markets fall together, and as one group their weak September could simply be chance."
  - "Before 1928 September showed no weakness, and against Treasury bills its losses could simply be chance. Since 2003, holding bills in September earned nothing extra after costs."
cover:
  image: /assets/images/articles/september-effect/cover.jpg
  alt: "Painting of herdsmen on horseback and on foot driving cattle down a hill in autumn, past bare and brown trees, with a river valley, rocky hills and dark storm clouds behind them."
  credit: "The Return of the Herd, Pieter Bruegel the Elder, 1565, public domain (Kunsthistorisches Museum Vienna, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_(I)_-_The_Return_of_the_Herd_(1565).jpg"
  position: "50% 62%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1928 to 2025 the S&P 500 fell 1.1% in the average September. In the average other month it rose 0.8%, and no month did worse than September.

Is September really the worst month for stocks? In the US since 1928 it is, by a margin too large to be chance. Most other stock markets also had a weak September from 2000 to 2025, though there the gap could simply be chance. Before 1928, however, September showed no weakness at all. Since 2003 the gap has been smaller, and compared with cash rather than with the other months, September's losses could simply be chance.

The textbook says that stocks pay a reward for their risk, and there is no reason why that reward should skip one month of the year. A pattern that everyone knows about should also fade, because investors would sell before it starts. The test covers calendar months only, before taxes, so it says nothing about whether stocks pay over a full year, which they did by a wide margin. I use the month-end prices of the S&P 500 from 1928, Robert Shiller's monthly data from 1871, twelve other stock indices from 2000 and Kenneth French's US market returns from 1926, all to December 2025.

## September Was the Weakest Month of the S&P 500

[Mark Kamstra, Lisa Kramer and Maurice Levi](https://doi.org/10.1257/000282803321455322){:target="_blank"} wrote about it in the American Economic Review in 2003, where they found US returns at their lowest of the year in September, the month in which autumn begins. In the S&P 500 since 1928, September stands out from every other month:

{% capture code_months %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Toolkit

# Yahoo Finance has the index from December 1927, further back than FinancialModelingPrep
toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

# the average return, median and share of months up per calendar month
seasonality = toolkit.technicals.get_seasonality(close_column="Close")
per_month = seasonality["Average Return"]

# September against the other eleven months
historical = toolkit.get_historical_data(period="monthly")
returns = historical["Close"].pct_change().loc["1928-01":"2025-12"]
september = returns[returns.index.month == 9]
other_months = returns[returns.index.month != 9]


def worst_month_t(grid):
    """The lowest t-value of one calendar month against the other eleven, for a years x months grid."""
    t_values = []
    for m in range(12):
        a, b = grid[:, m], np.delete(grid, m, axis=1).ravel()
        t_values.append((a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))
    return min(t_values)


# shuffle the months within each year 5,000 times: how often is the worst month as weak as September?
grid = returns.values.reshape(-1, 12)
observed = worst_month_t(grid)
rng = np.random.default_rng(7)
shuffled = np.array([worst_month_t(np.array([rng.permutation(row) for row in grid])) for _ in range(5000)])
share_as_bad = (shuffled <= observed).mean()

# the average September without September 1931 and without the 1930s
without_1931 = september.drop(september.index[september.index.year == 1931]).mean()
no_1930s = returns[(returns.index.year < 1930) | (returns.index.year >= 1940)]
september_without_1930s = no_1930s[no_1930s.index.month == 9].mean()
```
{% endcapture %}
{% include ft-chart.html id="sep-months" src="/assets/data/article-charts.json" label="Average price return of the S&P 500 in each calendar month, January 1928 to December 2025" code=code_months mcp="Get the monthly historical closing prices of the S&P 500 index ^GSPC from Yahoo Finance between December 1927 and December 2025. From those month-end closes, what was the average return in each calendar month, and how often did each month rise?" %}

**Over the 98 Septembers from 1928 to 2025 the S&P 500 fell 1.1% on average, against a rise of 0.8% in the average other month.** It fell in more than half of all Septembers, and September was the only month with a clear average loss.

With twelve months to choose from, one of them will always look bad, so the worst month needs a stricter test than any month picked in advance. I shuffled the months within each year 5,000 times and looked at the worst month every time. A month as weak as September came up in about 3 of every 1,000 shuffles, so picking the worst month after the fact doesn't explain it. It is a real effect in this data.

## September Trailed the Other Months in Every Decade

A pattern that rests on a few bad years shows up in some decades and not in others. September fell short of the other months in every decade since 1928:

{% capture code_decades %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], start_date="1927-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="monthly")
returns = historical["Close"].pct_change().loc["1928-01":"2025-12"]


def september_gap(r):
    return r[r.index.month == 9].mean() - r[r.index.month != 9].mean()


# September minus the other months per decade
per_decade = returns.groupby(returns.index.year // 10 * 10).apply(september_gap)

# before and after Kamstra, Kramer and Levi's article of March 2003
for start, end in [("1928", "2002"), ("2003", "2025")]:
    r = returns.loc[start:end]
    print(start, end, r[r.index.month == 9].mean(), r[r.index.month != 9].mean(), (r[r.index.month == 9] > 0).mean())
```
{% endcapture %}
{% include ft-chart.html id="sep-decades" src="/assets/data/article-charts.json" label="Average September return of the S&P 500 minus the other months per decade, and before and after 2003, January 1928 to December 2025" code=code_decades mcp="Using the monthly closing prices of the S&P 500 index ^GSPC from Yahoo Finance, what was the average September return minus the average return of the other eleven months in each decade between 1928 and 2025?" %}

**September trailed the other months in every decade since 1928, though after 2003 its shortfall was smaller and could simply be chance.** From 1928 to 2002 September was on average 2.1 percentage points behind the other months. From 2003 to 2025 it was 1.4 points behind, and the index rose in a little more than half of those Septembers.

That smaller gap is what you would expect once a pattern is well known, but 23 Septembers are too few to say that it has faded. The 2020s show how much a handful of years can move it: four Septembers in a row fell, from 2020 to 2023, and those of 2024 and 2025 rose.

## Before 1928 September Had No Weakness

A pattern found in one period should also show up in the years before it. Shiller's data on the S&P Composite index goes back to 1871. His prices are monthly averages of daily closes, so part of a fall late in September lands in his October, and I count the two months together and compare his early years only with his own later ones:

{% capture code_shiller %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
change = shiller["Price"].pct_change().loc["1871-02":"2025-12"]

for start, end in [("1871-02", "1927-12"), ("1928-01", "2025-12")]:
    r = change.loc[start:end]
    per_month = r.groupby(r.index.month).mean()
    autumn = r[r.index.month.isin([9, 10])].mean()
    rest = r[~r.index.month.isin([9, 10])].mean()
    print(start, end, per_month.round(4).to_dict(), "September and October", autumn, "other months", rest)
```
{% endcapture %}
{% include ft-chart.html id="sep-before" src="/assets/data/article-charts.json" label="Average monthly change of Shiller's S&P Composite price in each calendar month, 1871 to 1927 and 1928 to 2025" code=code_shiller mcp="Using Robert Shiller's U.S. stock market data, what was the average monthly change of the S&P Composite price in each calendar month between February 1871 and December 1927, and between January 1928 and December 2025?" %}

**From 1871 to 1927 September was the third best month in Shiller's data, and September and October together did as well as the other ten months.** Measured the same way, those two months were the weakest of the year from 1928 to 2025.

So in the longest US data the September effect starts around the late 1920s, and 57 years before that show no trace of it. Like the Sell in May pattern, which in [the same data](/articles/sell-in-may) only appears around the middle of the 20th century, it belongs to the period since the late 1920s, and the data can't say whether it will last.

## Most Markets Had a Weak September Too

If September were a quirk of the US, other markets would not share it. Over the same 26 years, from 2000 to 2025, thirteen stock indices from Toronto to Sydney give a check:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

indices = ["^GSPC", "^GSPTSE", "^FTSE", "^GDAXI", "^FCHI", "^AEX", "^SSMI", "^IBEX", "^N225", "^HSI", "^KS11", "^BSESN", "^AXJO"]
toolkit = Toolkit(indices, start_date="1999-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)

historical = toolkit.get_historical_data(period="monthly")
returns = historical["Close"][indices].pct_change().loc["2000-01":"2025-12"]
is_september = returns.index.month == 9

# September against the other months, and where September ranks from the worst
table = pd.DataFrame(
    {
        "September": returns[is_september].mean(),
        "Other months": returns[~is_september].mean(),
        "Rank from the worst": returns.groupby(returns.index.month).mean().rank().loc[9],
    }
)

# the thirteen markets averaged into one, and how many of them fell in each September
average = returns.mean(axis=1)
as_one_market = average[is_september].mean(), average[~is_september].mean()
markets_down = (returns[is_september] < 0).sum(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="sep-markets" src="/assets/data/article-charts.json" label="Average return in September and in the other months of thirteen stock indices, January 2000 to December 2025" code=code_markets mcp="Using the monthly closing prices from Yahoo Finance of the S&P/TSX ^GSPTSE, the FTSE 100 ^FTSE, the DAX ^GDAXI, the CAC 40 ^FCHI and the S&P/ASX 200 ^AXJO between December 1999 and December 2025, what was the average return in September and in the other eleven months?" %}

**From 2000 to 2025 September was below the average month in 12 of the 13 markets, and the worst month of all in seven of them.** Only India's Sensex did better in September than in an ordinary month.

That agreement counts for less than it seems, because these markets rise and fall together. In 11 of the 26 Septembers at least ten of the thirteen fell, among them September 2001, after the attacks of 11 September, and September 2008, when Lehman Brothers went bankrupt. Averaged into one market, the thirteen had a weak September that could simply be chance.

Why September? Kamstra, Kramer and Levi link it to the longer nights of autumn and the low mood that comes with them, and expect the weak month to fall six months later in the southern hemisphere, around March. In Australia's S&P/ASX 200, however, September was the worst month too, although it is spring there, and March was only a little below zero. The authors themselves found the pattern in Australia less clear and expected a weaker effect closer to the equator, so this is one market that follows the others more than a disproof. [Lily Fang, Chunmei Lin and Yuping Shao](https://doi.org/10.1111/fima.12182){:target="_blank"} point instead to the month after the summer school holidays: in their reading, investors pay less attention during the holidays, so bad news reaches prices later. The data shows when the weakness came, but it can't say which of these explanations, if either, is right.

## Against Cash, September Could Simply Be Chance

The tests above compare September with the other months. An investor who avoids September holds cash for that month, so the test that matters for them is September against Treasury bills, short-term loans to the US government that pay close to the interest rate of the day. French's returns for the whole US market include dividends:

{% capture code_cash %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's daily US market return above Treasury bills, and the bill rate, compounded to months
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"]).loc[:"2025-12-31"]
month = factors.index.asfreq("M")
market = (1 + factors["Mkt-RF"] + factors["RF"]).groupby(month).prod() - 1
bills = (1 + factors["RF"]).groupby(month).prod() - 1

# September's return above bills per period, and how often the market beat bills
for start, end in [("1926", "1949"), ("1950", "2002"), ("2003", "2025"), ("1926", "2025")]:
    m, b = market.loc[start:end], bills.loc[start:end]
    gap = m[m.index.month == 9] - b[b.index.month == 9]
    print(start, end, gap.mean(), (gap > 0).mean())


def per_year(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


# holding the market all year, or bills in September, with an assumed cost of 0.25% per switch
results = {}
for start, end in [("1926", "2025"), ("1950", "2025"), ("2003", "2025")]:
    m, b = market.loc[start:end], bills.loc[start:end]
    bills_in_september = pd.Series(np.where(m.index.month == 9, b, m), index=m.index)
    after_costs = bills_in_september - np.where(m.index.month.isin([9, 10]), 0.0025, 0)
    results[f"{start} to {end}"] = {
        "Held all year": per_year(m),
        "Bills in September": per_year(bills_in_september),
        "Bills in September after costs": per_year(after_costs),
    }
results = pd.DataFrame(results).T
```
{% endcapture %}
{% include ft-chart.html id="sep-cash" src="/assets/data/article-charts.json" label="Average September return of the US stock market minus Treasury bills per period, and the return per year of holding the market all year or bills in September, July 1926 to December 2025" code=code_cash mcp="Using Kenneth French's US market return and one-month Treasury bill rate (daily, compounded to months), what was the average September return of the market minus the bill rate between 1926 and 2025, and in how many Septembers did the market beat bills?" %}

**From 1926 to 2025 the US market, with dividends, returned about 1 percentage point less than Treasury bills in the average September, a gap that could simply be chance.** The market still beat bills in about half of all Septembers, and the gap shrank from one period to the next.

A rule that held bills every September did earn more before costs: about 11.6% a year from 1926 to 2025, against 10.2% for holding the market all year. That record is a best case, though, because the month was chosen after looking at the data. From 2003 to 2025, with an assumed cost of 0.25% for each switch out and back in, the rule earned 11.7% a year, the same as holding on, and taxes on the sales come on top.

The result against the other months doesn't rest on one crash. Without September 1931, when Britain left the gold standard and the index lost almost a third, the average September was still a loss of 0.8%. Without the whole 1930s, September lost 0.6% against a gain of 0.8% in the other months.

## What This Means for a Seasonal Assumption

In the S&P 500 since 1928 September was the weakest month, in every decade and by a margin that a fair test for picking the worst month doesn't explain away. Most large markets shared it from 2000 to 2025. Before 1928, however, it was absent, its gap with the other months has been smaller since 2003, and against cash its losses could simply be chance.

For a professional, September is worth knowing about, but it gives little reason to change an allocation. A falling September says little on its own, because the index fell in more than half of all Septembers, and a rule that held cash for the month added nothing after costs from 2003 to 2025. Stocks still beat cash over the full year by a wide margin, and skipping a month means paying costs and taxes for a gain that may be chance.

The month matters more when you read results. A fund or a strategy that is measured over periods that end in early autumn can look worse than it is. Next to that, a backtest that sells in late summer should be checked without September before its result is trusted. The figure to watch is September's return against bills over each new decade. From 2003 to 2025 it was a shortfall of about 0.4 percentage points per September that could simply be chance, and the assumed costs of switching used it up.

### Data and method

**Source:** the S&P 500 month-end prices from December 1927 to December 2025 and those of the S&P/TSX, FTSE 100, DAX, CAC 40, AEX, SMI, IBEX 35, Nikkei 225, Hang Seng, KOSPI, Sensex and S&P/ASX 200 from December 1999, via Yahoo Finance, which goes back further for these indices than FinancialModelingPrep. Robert Shiller's [U.S. stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, January 1871 to December 2025. The daily Fama/French research factors from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, July 1926 to December 2025.

**How the series is built:** the index returns are month-end price changes in each index's own currency, without dividends, apart from the DAX, which reinvests them. Shiller's prices are monthly averages of daily closes. French's market is the value-weighted return of all US shares on the NYSE, AMEX and NASDAQ with dividends, and his bill rate is the one-month Treasury bill.

**What I did to it:** I compared the average September with the average of the other eleven months, with a t-value that allows for different variances, and call a gap too large to be chance from a t-value of 2. The t-values are in the charts' notes. Because September was picked as the worst of twelve months, I also shuffled the twelve monthly returns within each year 5,000 times and counted how often the worst month was as weak as September. I split the S&P 500 at 2003, the year Kamstra, Kramer and Levi's article appeared. For Shiller's data I compared 1871 to 1927 with 1928 to 2025 on his own measure, and September and October together, because his monthly averages move part of a late-September fall into October. For the thirteen markets I used the same years, 2000 to 2025, and tested their average per month as one series. For cash I compounded French's daily returns into months and held bills in September; the cost of 0.25% per switch is an assumption, not a measured cost.

**Limits:** 98 Septembers in the S&P 500, 57 before 1928 in Shiller's data and 26 per market after 2000 are not many, and the markets move together. The month was chosen after looking at the data, which the shuffle test allows for but the strategy figures don't. Index returns are before costs and taxes. French updates his library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices, Shiller's data and French's files ([technicals docs](/projects/financetoolkit/docs/technicals)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mark Kamstra, Lisa Kramer and Maurice Levi, [Winter Blues: A SAD Stock Market Cycle](https://doi.org/10.1257/000282803321455322){:target="_blank"} (American Economic Review, 2003). Lily Fang, Chunmei Lin and Yuping Shao, [School Holidays and Stock Market Seasonality](https://doi.org/10.1111/fima.12182){:target="_blank"} (Financial Management, 2018). Josef Lakonishok and Seymour Smidt, [Are Seasonal Anomalies Real? A Ninety-Year Perspective](https://doi.org/10.1093/rfs/1.4.403){:target="_blank"} (Review of Financial Studies, 1988).

{% include ft-charts-script.html %}
