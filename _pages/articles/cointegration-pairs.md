---
title: "Cointegration Tested: Share Pairs Rarely Pass Twice"
seo_title: "Cointegration Tested: Do Stock Pairs Stay Cointegrated?"
date: 2035-04-17 15:00:00 +0200
last_modified_at: 2035-04-17
permalink: /articles/cointegration-pairs
excerpt: "Pairs of S&P 500 shares in the same industry that passed the Engle-Granger cointegration test over three years passed it again over the next three about 11% of the time, hardly more often than the 10% of pairs that had failed."
description: "Cointegration tested on S&P 500 pairs and Brent and WTI oil, 1990 to 2025: a pair that passed the Engle-Granger test over three years passed again 11% of the time."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Two prices that each wander at random can still be tied together, and a test from 1987 tells you when they are. The question is what a pass on a few years of prices tells you about the years after."
key_points:
  - "Of the pairs of S&P 500 shares in the same industry that passed the Engle-Granger test over three years, about 11% passed again over the next three, against about 10% of the pairs that had failed."
  - "Brent and WTI crude oil stayed within $3 a barrel of each other in nine of ten months from 1990 to 2010, until transport bottlenecks near Cushing pushed the gap to $25 in 2011."
  - "Three years of weekly prices are too few for a slow link: in made-up pairs whose gap halves in about a quarter, the test found the link less than a quarter of the time."
cover:
  image: /assets/images/articles/cointegration-pairs/cover.jpg
  alt: "Painting of a woman in a long striped dress, seen from behind with a parasol in her hand, walking down a misty street while two small dogs run ahead of her."
  credit: "How we lost poor Flossie, Charles Conder, 1889, Art Gallery of South Australia, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Charles_Conder_-_How_we_lost_poor_Flossie_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Charles Conder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1987 Robert Engle and Clive Granger published a test for whether two prices that each wander at random are tied together over the long run.[^eg] They called such a pair cointegrated, and Granger received a share of the 2003 Nobel prize in economics for the idea. It sits behind most pairs trades and many hedges: if the gap between two prices keeps coming back to its usual size, a trader can bet on it closing and a risk manager can hedge one price with the other.

Cointegration is real where something holds two prices together. Brent and WTI crude oil, which refiners can swap for one another, passed the test over twenty years beyond any doubt. The harder question is what a pass on a few years of share prices says about the years after. Among pairs of S&P 500 shares in the same industry from 1990 to 2025, about one pair in nine that passed over three years passed again over the next three, hardly more often than pairs that had failed. Related shares may well be linked, but three years of prices are too few for the test to tell.

I use the World Bank's monthly oil prices from 1990, and the weekly total-return prices of the companies in the S&P 500, with the members of each date, to the end of 2025.

## Brent and WTI Stayed Within a Few Dollars for Twenty Years

Michael Murray explained cointegration with a drunk walking her dog.[^murray] Each of them wanders at random, so neither path can be predicted, but when the dog strays too far it comes back to her, and the distance between them keeps returning to its usual size. Correlation asks whether two prices move the same way from week to week. Cointegration asks whether the gap between their levels keeps closing.

Brent, the North Sea crude, and West Texas Intermediate (WTI), the American one priced at Cushing in Oklahoma, are the textbook case. The price of oil went from about $10 a barrel to $134 between 1990 and 2010, yet the two hardly drifted apart:

{% capture code_oil %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity=["Crude oil Brent", "Crude oil WTI"])
gap = oil["Crude oil Brent"] - oil["Crude oil WTI"]

# the Engle-Granger test on the logarithm of the prices, per period and per six years
periods = [("1990-01", "2010-12"), ("2011-01", "2015-12")] + [(f"{y}-01", f"{y + 5}-12") for y in range(1990, 2026, 6)]
for start, end in periods:
    econometrics = Econometrics(data=np.log(oil.loc[start:end]))
    test = econometrics.get_engle_granger_cointegration().loc[("Crude oil Brent", "Crude oil WTI")]
    print(start, end, round(test["Engle-Granger Statistic"], 2), round(test["P-Value"], 3))

# the Gregory-Hansen test allows one shift in the link and estimates its date
econometrics = Econometrics(data=np.log(oil))
gregory_hansen = econometrics.get_engle_granger_cointegration(method="gregory_hansen")
```
{% endcapture %}
{% include ft-chart.html id="coi-oil" src="/assets/data/article-charts.json" label="Monthly average price of Brent and WTI crude oil, the gap between them, and the Engle-Granger cointegration test per six years, 1990 to 2025" code=code_oil mcp="What were the World Bank's monthly average prices of Brent and WTI crude oil from January 1990 to December 2025, and does the Gregory-Hansen cointegration test find a link between the two with a shift, and in which month?" %}

In nine of ten months the two were within $3 a barrel of each other, and WTI was usually the dearer one, by about $1.30 on average. Over these twenty years the test finds a link beyond any doubt, and the reason for it is physical. A refiner can switch between crudes of about the same quality, and American refiners bought imported crude priced like Brent next to WTI, so when one grew too dear they bought more of the other and the gap closed again.

## In 2011 the Barrels Could Not Move

**The link broke when the oil could not get out of Cushing fast enough.** Transport bottlenecks near Cushing held American crude back, and it sold at a discount to Brent.[^eia] In the autumn of 2011 Brent cost $25 a barrel more than WTI on a monthly average, and over the five years from 2011 to 2015 the gap averaged about $11. Over those five years the test finds no link at all. A version of the test by Allan Gregory and Bruce Hansen, which allows the link to shift once, puts the shift in the autumn of 2010, a few months before the gap opened.[^gh]

Even this pair didn't pass every time. Tested on six years at a time, Brent and WTI passed in four of the six windows, and they failed from 2002 to 2007, when the gap was still only a few dollars. So a link the test finds beyond doubt over twenty years can still be missed on six, and a professional who tests shares rarely has twenty steady years to work with.

## Coca-Cola and PepsiCo Passed Once in Twelve Tries

Coca-Cola and PepsiCo look like the perfect pair: two companies selling soft drinks to the same shops and the same customers. With dividends reinvested, both shares rose about 35-fold from 1990 to 2025 and ended almost level with each other. Yet the test, run on each three years in turn, found a link between them only once, in the three years from 2020 to 2022:

{% capture code_kopep %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Econometrics, Toolkit

toolkit = Toolkit(["KO", "PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None, start_date="1990-01-01", end_date="2025-12-31")

prices = toolkit.get_historical_data(period="weekly")["Adj Close"]
prices.index = prices.index.to_timestamp()

growth = prices.iloc[-1] / prices.iloc[0]
correlation = prices.pct_change().corr().loc["KO", "PEP"]

# the Engle-Granger test on the logarithm of the weekly prices of every three years, Coca-Cola as the dependent share
for start in range(1990, 2026, 3):
    econometrics = Econometrics(data=np.log(prices.loc[str(start):str(start + 2)]))
    test = econometrics.get_engle_granger_cointegration().loc[("KO", "PEP")]
    print(start, start + 2, round(test["Engle-Granger Statistic"], 2), test["Cointegrated (5%)"])
```
{% endcapture %}
{% include ft-chart.html id="coi-kopep" src="/assets/data/article-charts.json" label="Total-return price of Coca-Cola and PepsiCo from 1990 to 2025 and the Engle-Granger cointegration test per three years" code=code_kopep mcp="Are Coca-Cola (KO) and PepsiCo (PEP) cointegrated on weekly prices according to the Engle-Granger test in each three-year period from 1990-1992 to 2023-2025?" %}

One pass in twelve tries is about what chance alone gives, since the test is built to pass one pair in twenty that has no link at all. On the way from 1990 to 2025 one share ran ahead of the other for years at a time, and a gap that takes years to close looks to the test like no link. PepsiCo also sells snacks, which Coca-Cola doesn't, so the two businesses are less alike than their drinks.

## A Pass Did Not Predict the Next One

To see whether this holds more widely, I tested every pair of S&P 500 shares in the same industry in one three-year window and again in the next, from the early 1990s to 2025. The members are those in the index at the end of the year before, so the test only uses what was known at the time, and the industries are those of the Finance Database. On average about one pair in ten passed in a window.

A pass said little about the next three years:

{% capture code_repeat %}
```python
# pip install financetoolkit financedatabase
import financedatabase as fd
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Econometrics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the members of the S&P 500 at the end of every year, including those that left it later
members = {year: set(discovery.get_index_constituents(index="S&P 500", date=f"{year}-12-31").index) for year in range(1989, 2026)}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, benchmark_ticker=None, start_date="1989-01-01", end_date="2025-12-31", rounding=None)

prices = toolkit.get_historical_data(period="weekly")["Adj Close"]
prices.index = prices.index.to_timestamp()
prices = prices.where(prices > 0)

equities = fd.Equities().select()
industry = equities[~equities.index.duplicated()]["industry"].reindex(tickers).dropna()
second_class = {"GOOG", "FOX", "NWS", "DISCK", "DISCB", "UA", "CMCSK", "VIA", "LBTYK", "ZG", "BF.A", "HEI.A", "LEN.B", "MOG.B", "BRK.A"}


def engle_granger(window):
    """Engle-Granger test of every pair, on log prices, the first ticker in the alphabet as the dependent."""
    econometrics = Econometrics(data=np.log(window))
    result = econometrics.get_engle_granger_cointegration().reset_index()
    return result[result["Dependent"] < result["Independent"]].set_index(["Dependent", "Independent"])["Cointegrated (5%)"]


def stale(window):
    # a price that did not change in more than 5% of the weeks was carried forward, not traded
    return (window.diff() == 0).mean() > 0.05


def persistence(years, rng):
    rows = []
    for start in range(1990, 2026 - 2 * years + 1, years):
        first, second = (str(start), str(start + years - 1)), (str(start + years), str(start + 2 * years - 1))
        names = [t for t in sorted(members[start - 1]) if t in prices.columns and t in industry.index and t not in second_class]
        names = [t for t in names if prices.loc[first[0]:second[1], t].notna().all()]
        names = [t for t in names if not stale(prices.loc[first[0]:first[1], t]) and not stale(prices.loc[second[0]:second[1], t])]
        groups = pd.Series(industry[names].values, index=names)
        shuffled = pd.Series(rng.permutation(groups.values), index=names)  # the same shares in industries dealt at random
        for kind, labels in (("same", groups), ("shuffled", shuffled)):
            for _, group in labels.groupby(labels):
                group = sorted(group.index)
                if len(group) < 2:
                    continue
                before, after = (engle_granger(prices.loc[a:b, group]) for a, b in (first, second))
                old, new = np.log(prices.loc[first[0]:first[1], group]), np.log(prices.loc[second[0]:second[1], group])
                for a, b in before.index:
                    if kind == "shuffled" and groups[a] == groups[b]:
                        continue
                    # the gap with the hedge ratio of the first window, kept unchanged in the second
                    slope, intercept = np.polyfit(old[b], old[a], 1)
                    gap_old, gap_new = old[a] - intercept - slope * old[b], new[a] - intercept - slope * new[b]
                    in_range = ((gap_new - gap_old.mean()).abs() <= 2 * gap_old.std()).mean()
                    rows.append({"start": start, "kind": kind, "before": before[(a, b)], "after": after[(a, b)], "in range": in_range})
    return pd.DataFrame(rows)


table = persistence(3, np.random.default_rng(0))
# the share of pairs that passed in the next three years, by result in the three years before
summary = table.groupby(["kind", "before"])[["after", "in range"]].mean()
pass_rate = table.groupby("kind")["before"].mean()
```
{% endcapture %}
{% include ft-chart.html id="coi-repeat" src="/assets/data/article-charts.json" label="Share of pairs of S&P 500 shares in the same industry that passed the cointegration test in the next three years, and share of weeks their gap stayed in its old range, by result in the three years before, 1990 to 2025" code=code_repeat mcp="With the Engle-Granger test on weekly prices, is any pair of JPMorgan Chase (JPM), Bank of America (BAC), Citigroup (C) and Wells Fargo (WFC) cointegrated from 2017 to 2019, or from 2020 to 2022?" %}

**Of the pairs that passed, about 11% passed again three years later, against about 10% of the pairs that had failed.** Across the eleven windows that gap could simply be chance. A second check is closer to how a hedge is used in practice. It keeps the hedge ratio from the first three years and counts how often the gap stays within its old range in the next three. In made-up prices, a pair that really is linked, with a gap that halves in about a quarter, keeps its gap in range in about three quarters of the weeks, and two prices with no link in about half. The pairs of shares that had passed kept their gap in range in less than half of the weeks, no better than prices with no link at all. My reading is that the regression behind the test fits the first three years as closely as it can, so a pair partly passes because its old range looks narrow, and that narrow range didn't hold.

## Where It Misleads

### A Slow Link Looks Like No Link

The test needs time, and the slower the gap between two prices closes, the more years of data it takes before the test can tell a link from chance. To see how much, I made up pairs of prices that really are linked, with three years of weekly data each, and ran the same test on them:

{% capture code_power %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Econometrics

rng = np.random.default_rng(1)
weeks = 157  # three years of weekly prices
index = pd.date_range("2000-01-07", periods=weeks, freq="W-FRI")


def share_passing(half_life=None, pairs=1000):
    """Share of made-up pairs that pass the Engle-Granger test: B a random walk, A the same walk plus a gap
    that halves on average in half_life weeks, or a second random walk without a link (half_life None)."""
    passed = 0
    for _ in range(pairs):
        b = np.cumsum(rng.normal(0, 0.035, weeks))
        if half_life is None:
            a = np.cumsum(rng.normal(0, 0.035, weeks))
        else:
            phi = 0.5 ** (1 / half_life)
            gap = np.zeros(weeks)
            gap[0] = rng.normal(0, 0.08)
            shocks = rng.normal(0, 0.08 * np.sqrt(1 - phi**2), weeks)
            for t in range(1, weeks):
                gap[t] = phi * gap[t - 1] + shocks[t]
            a = b + gap
        econometrics = Econometrics(data=pd.DataFrame({"A": a, "B": b}, index=index))
        passed += bool(econometrics.get_engle_granger_cointegration().loc[("A", "B"), "Cointegrated (5%)"])
    return passed / pairs


results = {"No link": share_passing(None, pairs=3000)}
for label, half_life in [("A month", 4), ("A quarter", 13), ("Half a year", 26), ("A year", 52)]:
    results[label] = share_passing(half_life)


def in_range(half_life=None, pairs=3000):
    """Share of the weeks in which the gap stays within its old range (average plus or minus two standard
    deviations) over the second three years, with the hedge ratio fitted on the first three."""
    shares = []
    for _ in range(pairs):
        b = np.cumsum(generator.normal(0, 0.035, 2 * weeks))
        if half_life is None:
            a = np.cumsum(generator.normal(0, 0.035, 2 * weeks))
        else:
            phi = 0.5 ** (1 / half_life)
            gap = np.zeros(2 * weeks)
            gap[0] = generator.normal(0, 0.08)
            shocks = generator.normal(0, 0.08 * np.sqrt(1 - phi**2), 2 * weeks)
            for t in range(1, 2 * weeks):
                gap[t] = phi * gap[t - 1] + shocks[t]
            a = b + gap
        slope, intercept = np.polyfit(b[:weeks], a[:weeks], 1)
        before, after = a[:weeks] - intercept - slope * b[:weeks], a[weeks:] - intercept - slope * b[weeks:]
        shares.append((np.abs(after - before.mean()) <= 2 * before.std()).mean())
    return np.mean(shares)


generator = np.random.default_rng(2)
stays_in_range = {label: in_range(half_life) for label, half_life in [("No link", None), ("A month", 4), ("A quarter", 13), ("Half a year", 26), ("A year", 52)]}
```
{% endcapture %}
{% include ft-chart.html id="coi-power" src="/assets/data/article-charts.json" label="Share of simulated pairs of prices that pass the cointegration test on three years of weekly data, by how fast the gap between the two closes" code=code_power mcp="Using the Engle-Granger test on weekly prices from January 2023 to December 2025, are Visa (V) and Mastercard (MA) cointegrated, and what is the half-life of their spread in the pairs trading statistics?" %}

**When the gap halved in about a month, the test found the link 85% of the time, and when it took a quarter, only 23%.** With a gap that takes half a year or more, the test passed only a little more often than on two prices with no link at all. So a failed test on three years is no proof that two shares aren't linked. It is also why passes don't repeat: for most pairs the test can't tell either way, so a pass is mostly the luck of the draw.

### Chance Passes Crowd Out Real Ones

At the 5% level the test is built to pass about one pair in twenty that has no link at all, and on three years of made-up random prices it passed about 7% of them. As a check, I dealt the same shares into industries at random, so that each pair held two companies from different industries. Those pairs passed in the first window almost as often as pairs from the same industry, about 8% of the time against 9%. With thousands of pairs tested, a list of the pairs that passed is mostly a list of chance passes.

### Longer or Shorter Windows Don't Change It

More data gives the test more power, so I reran it on two-year and five-year windows:

{% capture code_window %}
```python
# pip install financetoolkit financedatabase
import financedatabase as fd
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Econometrics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

members = {year: set(discovery.get_index_constituents(index="S&P 500", date=f"{year}-12-31").index) for year in range(1989, 2026)}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, benchmark_ticker=None, start_date="1989-01-01", end_date="2025-12-31", rounding=None)

prices = toolkit.get_historical_data(period="weekly")["Adj Close"]
prices.index = prices.index.to_timestamp()
prices = prices.where(prices > 0)

equities = fd.Equities().select()
industry = equities[~equities.index.duplicated()]["industry"].reindex(tickers).dropna()
second_class = {"GOOG", "FOX", "NWS", "DISCK", "DISCB", "UA", "CMCSK", "VIA", "LBTYK", "ZG", "BF.A", "HEI.A", "LEN.B", "MOG.B", "BRK.A"}


def engle_granger(window):
    econometrics = Econometrics(data=np.log(window))
    result = econometrics.get_engle_granger_cointegration().reset_index()
    return result[result["Dependent"] < result["Independent"]].set_index(["Dependent", "Independent"])["Cointegrated (5%)"]


def stale(window):
    return (window.diff() == 0).mean() > 0.05


# pairs in the same industry, tested in back-to-back windows of two, three and five years
for years in [2, 3, 5]:
    rows = []
    for start in range(1990, 2026 - 2 * years + 1, years):
        first, second = (str(start), str(start + years - 1)), (str(start + years), str(start + 2 * years - 1))
        names = [t for t in sorted(members[start - 1]) if t in prices.columns and t in industry.index and t not in second_class]
        names = [t for t in names if prices.loc[first[0]:second[1], t].notna().all()]
        names = [t for t in names if not stale(prices.loc[first[0]:first[1], t]) and not stale(prices.loc[second[0]:second[1], t])]
        groups = pd.Series(industry[names].values, index=names)
        for _, group in groups.groupby(groups):
            group = sorted(group.index)
            if len(group) < 2:
                continue
            before, after = (engle_granger(prices.loc[a:b, group]) for a, b in (first, second))
            rows += [{"before": before[pair], "after": after[pair]} for pair in before.index]
    table = pd.DataFrame(rows)
    print(years, table.groupby("before")["after"].mean().to_dict())
```
{% endcapture %}
{% include ft-chart.html id="coi-window" src="/assets/data/article-charts.json" label="Share of pairs of S&P 500 shares in the same industry that passed the cointegration test again, by window length, 1990 to 2025" code=code_window mcp="With the Engle-Granger test on weekly prices, is any pair of Home Depot (HD), Lowe's (LOW), Target (TGT) and Walmart (WMT) cointegrated over the five years from 2010 to 2014?" %}

With two years of data, about 11% of the earlier passes repeated, the same as for the pairs that had failed. With five years, the earlier passes did slightly worse than the failures, about 8% against 10%, so in no version did a pass give a pair a head start.

## What This Means for a Pairs or Hedge Model

**I would treat a passed cointegration test on a few years of share prices as a lead that still needs checking.** The link that held in this data had a reason outside the prices: refiners who could swap one crude for the other. Two companies in the same industry rarely have a reason that strong, and their passes repeated about as often as those of pairs that had failed. It also fits how little [the simple pairs trading rule earned after 2002](/articles/pairs-trading), the last year of the study that made it famous, since that rule also chooses its pairs from their past prices.

For a model that relies on a spread, the test is a start. What it needs next is a reason the two prices can't drift apart for long, a test on years that were not used to choose the pair, and a watch on what could break the link, such as the capacity of a pipeline or a deal that changes one of the companies. Brent and WTI lost their link while the bottlenecks near Cushing lasted and passed again in the later windows, while Coca-Cola and PepsiCo, for all their likeness, passed the test about as often as chance would.

[^eg]: [Robert F. Engle and C. W. J. Granger, Co-Integration and Error Correction: Representation, Estimation, and Testing, Econometrica (1987)](https://doi.org/10.2307/1913236){:target="_blank"}
[^murray]: [Michael P. Murray, A Drunk and Her Dog: An Illustration of Cointegration and Error Correction, The American Statistician (1994)](https://doi.org/10.1080/00031305.1994.10476017){:target="_blank"}
[^eia]: [US Energy Information Administration, 2011 Brief: Brent crude oil averages over $100 per barrel in 2011, Today in Energy, 12 January 2012](https://www.eia.gov/todayinenergy/detail.php?id=4550){:target="_blank"}
[^gh]: [Allan W. Gregory and Bruce E. Hansen, Residual-Based Tests for Cointegration in Models with Regime Shifts, Journal of Econometrics (1996)](https://doi.org/10.1016/0304-4076(69)41685-7){:target="_blank"}

### Data and method

**Source:** the World Bank's Commodity Price Data (The Pink Sheet), monthly averages of Brent and WTI crude oil, January 1990 to December 2025. The members of the S&P 500 (S&P Dow Jones Indices) at the end of every year from 1989 to 2025, and their weekly total-return prices from FinancialModelingPrep and, where it has none, Yahoo Finance, January 1989 to December 2025. The industries come from the Finance Database.

**How the series are built:** the oil prices are averages of the daily prices in each month. The share prices are adjusted for splits and dividends and taken at the end of each week. Shares without an industry in the Finance Database or without a price throughout both windows are left out, which drops most companies that went bankrupt or were bought long ago; the first windows of the 1990s cover about 80 members and those from 2017 more than 400.

**What I did to it:** every test is the Engle-Granger test on the logarithm of the prices, at the 5% level, with the lag length chosen by the Akaike criterion and MacKinnon's p-values. A pair of shares passes when the test finds a link with the ticker first in the alphabet as the dependent share. Windows run back to back from 1990 (three years: 1990-92 against 1993-95, up to 2020-22 against 2023-25), with the members at the end of the year before the first window. I left out second share classes and shares whose price did not change in more than 5% of the weeks, which are prices carried forward rather than trades. The difference between the pass rates after a pass and after a fail, taken per window, has a t-value of -0.6 across the 11 windows, and the average of the per-window differences is slightly below zero. The old range of the gap is its average plus or minus two standard deviations in the first window, with the hedge ratio from an ordinary regression of the first window kept in the second. The shuffled industries deal the same shares into industries of the same sizes at random and keep only pairs of different real industries. The simulated pairs are 157 weeks of made-up log prices, a random walk and the same walk plus a gap that halves on average in the given time (314 weeks for the check of the old range, fitted on the first half); two independent random walks passed 7.2% of the time, a little more than the 5% the test is built for. The Gregory-Hansen test allows one level shift in the oil link.

**Limits:** a pass at the 5% level is weak evidence on its own, and three years of weekly prices give the test little power against a gap that closes slowly. The test depends on which share is the dependent one, so the rule takes the first in the alphabet for every pair. The early windows rest on the members that have data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the World Bank's commodity prices, past index members and weekly prices and runs the [Engle-Granger test](/projects/financetoolkit/docs/econometrics/engle-granger-cointegration). The Python button on each chart shows the code and the MCP button a question that returns data behind it.

**Further reading:** Robert F. Engle and C. W. J. Granger, [Co-Integration and Error Correction: Representation, Estimation, and Testing](https://doi.org/10.2307/1913236){:target="_blank"} (Econometrica, 1987). Allan W. Gregory and Bruce E. Hansen, [Residual-Based Tests for Cointegration in Models with Regime Shifts](https://doi.org/10.1016/0304-4076(69)41685-7){:target="_blank"} (Journal of Econometrics, 1996). C. W. J. Granger and P. Newbold, [Spurious Regressions in Econometrics](https://doi.org/10.1016/0304-4076(74)90034-7){:target="_blank"} (Journal of Econometrics, 1974).

{% include ft-charts-script.html %}
