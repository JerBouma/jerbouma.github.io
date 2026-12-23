---
title: "Credit Spreads and Defaults: What Corporate Bonds Paid"
seo_title: "Credit Spread and Default History: What Corporate Bonds Paid"
date: 2029-07-31 15:00:00 +0200
last_modified_at: 2027-09-16
permalink: /articles/credit-spread-default-history
excerpt: "From 2000 to 2025 Baa corporate bonds paid about 2.5 percentage points a year more than US Treasuries, and defaults took less than a tenth of that. Much of the rest was pay for bad years, when corporate bonds fell together with shares."
description: "Credit spread and default history: Baa bonds paid about 2.5 points a year over Treasuries from 2000 to 2025, and defaults took less than a tenth of it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Companies pay more to borrow than the US government because they can fail. The extra yield was much larger than the cost of those failures, and holders had to sit through bad years to earn it."
key_points:
  - "Companies rated Baa, the lowest investment grade, paid about 2.5 percentage points a year more than the US government to borrow from 2000 to 2025."
  - "Followed for ten years through every downgrade, these companies' defaults cost their bondholders less than a tenth of that extra yield."
  - "Much of the rest was pay for bad years. A high yield fund beat a Treasury fund over 34 years, but fell far behind it in the decade up to 2008."
cover:
  image: /assets/images/articles/credit-spread-default-history/cover.jpg
  alt: "Painting of a farming family in their kitchen, with the father holding his head at the table, while a bailiff stands with a paper in his hand and a clerk on the bed writes down their belongings."
  credit: "Sir David Wilkie, Distraining for Rent, 1815, National Galleries of Scotland, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Sir_David_Wilkie_-_Distraining_for_Rent_-_Google_Art_Project.jpg"
  position: "50% 70%"
  creator: "Sir David Wilkie"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 2000 and 2025 a US company with a Baa rating, the lowest that still counts as investment grade, paid about 2.5 percentage points a year more than the US government to borrow for the long term. In an average year only about one in 900 of the companies with the same rating at S&P failed to pay its debt.

Is that extra yield, the credit spread, a fair price for the risk of default? Defaults took less than a tenth of it. Much of the rest is pay for the years in which many companies get into trouble at once, when corporate bonds fall together with shares.

That is in line with the textbook. Lower ratings paid more because they did lose more, and the reward was there for holders who could sit through the bad years. I use Moody's corporate bond yields from 1919, the defaults of companies rated by S&P from 2000 and the returns of two bond funds from 1991, all up to December 2025. I leave out the risk that interest rates change as far as possible, since it has [its own premium](/articles/bond-term-premium-history).

## The Extra Yield Was Tiny in the 1960s and Huge After Lehman

The spread is the yield on a company's bonds minus the yield on a government bond, in percentage points (points from here on). It moves a lot. Early in 1966 a Baa company paid only 0.3 points more than the government, and at the end of 2008, three months after the bankruptcy of Lehman Brothers, it paid 6.0:

{% capture code_spread %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

# the Moody's yields come from FRED: set a free key in the
# FRED_API_KEY environment variable or as FixedIncome(..., fred_api_key="...")
fixedincome = FixedIncome(start_date="1919-01-01", end_date="2025-12-31")

# Baa over the 10-year Treasury, monthly from April 1953
spreads = fixedincome.get_moodys_corporate_bond_yields(period="monthly", spread=True, rounding=8)
baa = spreads["Baa"]

# Baa over Aaa, monthly from January 1919
yields = fixedincome.get_moodys_corporate_bond_yields(period="monthly", rounding=8)
over_aaa = yields["Baa"] - yields["Aaa"]

# every bond against a Treasury with the same payments, monthly from January 1973
matched = fixedincome.get_excess_bond_premium(rounding=8)["GZ Credit Spread"]

average = {name: series.loc["2000":].mean() for name, series in (("Baa", baa), ("Baa over Aaa", over_aaa), ("Matched", matched))}
```
{% endcapture %}
{% include ft-chart.html id="csd-spread" src="/assets/data/article-charts.json" label="Credit spreads of US corporate bonds, 1919 to 2025" code=code_spread mcp="What was the spread of Moody's Baa corporate bonds over the 10-year US Treasury every month from 1953 to 2025, and in which months was it at its lowest and highest?" %}**Since 2000 the spread averaged about 2.5 points, and at the end of 2025 it was 1.8, close to its average since 1953.**

Not all of this is pay for the risk of default. The bonds in Moody's average run for longer than ten years, and many can be repaid early by the company. A buyer wants to be paid for both. Aaa bonds, the safest corporate bonds, run just as long, and since 2000 Baa bonds paid about 1 point more than Aaa bonds.

## Defaults Are Rare Until the Rating Drops

A default means a company fails to pay its bondholders on time. A rating ranks companies by how likely that is, and the step that Moody's calls Baa is called BBB by S&P. Every step further down the scale had more companies that failed:

{% capture code_defaults %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2000-01-01", end_date="2025-12-31")

# the share of the companies per S&P rating that defaulted within the year
# (the register of ESMA answers slowly, so the first run takes a few minutes)
defaults = fixedincome.get_default_rates(agency="S&P", rounding=8)
defaults = defaults[["A", "BBB", "BB", "B", "CCC"]]

average = defaults.mean()
worst_year = defaults.idxmax()

# the same for companies rated by Moody's
moodys = fixedincome.get_default_rates(agency="Moody's", rounding=8)["Baa"].mean()
```
{% endcapture %}
{% include ft-chart.html id="csd-defaults" src="/assets/data/article-charts.json" label="Default rates of companies by S&P rating, 2000 to 2025" code=code_defaults mcp="What were the one-year default rates of companies rated A, BBB, BB, B and CCC by S&P in 2008, 2009 and 2010?" %}**Defaults rose steeply down the scale, from about one in 900 BBB companies a year to one in four of those rated CCC.**

For the lower ratings the average hides a lot. Companies rated B defaulted at about 3% in an average year, but in 2009 more than one in ten did. Somebody who bought B bonds after a few quiet years would have had a wrong idea of what can happen.

A default also doesn't take everything. Bondholders usually get part of their money back, and 40% is the customary assumption. With that recovery, more than 4% of the Baa companies would have to default every year before the losses used up a spread of 2.5 points. Even the B companies did not default that often on average.

## Defaults Took Less Than a Tenth of the Extra Yield

Looking only one year ahead makes a BBB bond look safer than it is. Companies often slide to a lower rating first and fail from there, when they no longer count as BBB. So I followed BBB companies for ten years through every later downgrade and compared what their defaults cost with the spread at the start. The worst time to buy was at the start of 2000, just before the dot-com bubble burst:

{% capture code_loss %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import FixedIncome

ratings = ["AAA", "AA", "A", "BBB", "BB", "B", "CCC", "CC"]
years = range(2000, 2026)

# set a free FRED key in the FRED_API_KEY environment variable or as FixedIncome(..., fred_api_key="...")
fixedincome = FixedIncome(start_date="1999-01-01", end_date="2025-12-31")

# the share that defaults per rating and year
# (the register of ESMA answers slowly, so the first run takes a while)
defaults = fixedincome.get_default_rates(agency="S&P", rounding=8).astype(float)
defaults.index = defaults.index.astype(str).astype(int)

# the Baa spread in December of every year
spread = fixedincome.get_moodys_corporate_bond_yields(period="monthly", spread=True, rounding=8)["Baa"]
spread.index = spread.index.astype(str)
december = {int(month[:4]): value for month, value in spread.items() if month.endswith("-12")}


def one_year(year):
    # the chance to move from each rating to another one, with default as the last state
    moves = fixedincome.get_rating_transition_matrix(agency="S&P", year=year, rounding=8)
    moves = moves.reindex(index=ratings, columns=ratings).astype(float).fillna(0.0)
    for rating in ratings:
        if moves.loc[rating].sum() == 0:
            moves.loc[rating, rating] = 1.0
    moves = moves.div(moves.sum(axis=1), axis=0).mul(1 - defaults.loc[year, ratings], axis=0)
    step = np.eye(len(ratings) + 1)
    step[:-1, :-1] = moves
    step[:-1, -1] = defaults.loc[year, ratings]
    return step


steps = {year: one_year(year) for year in years}

rows = {}
for start in range(2000, 2017):
    path = np.eye(len(ratings) + 1)
    for year in range(start, start + 10):
        path = path @ steps[year]
    defaulted = path[ratings.index("BBB"), -1]

    # the loss a year when 40% of the face value is recovered
    loss = -np.log(1 - defaulted) / 10 * (1 - 0.4)
    rows[start] = {"Spread": december[start - 1], "Defaulted": defaulted, "Loss a year": loss}

periods = pd.DataFrame(rows).T
part = periods["Loss a year"] / periods["Spread"]
```
{% endcapture %}
{% include ft-chart.html id="csd-loss" src="/assets/data/article-charts.json" label="Baa credit spread and the yearly default loss over the next ten years" code=code_loss mcp="What share of the companies that S&P rated BBB at the start of 2009 was upgraded, downgraded or in default at the end of that year?" %}**Over ten years defaults cost about 0.2 points a year, less than a tenth of the spread.**

Even for the bonds bought in 2000 the cost was 0.4 points a year, about a fifth of the spread at the time. Assuming that bondholders get nothing back in a default doesn't change the picture much.

Other researchers came to the same kind of result. In 2001 Edwin Elton, Martin Gruber and two co-authors called the part of the spread that pays for expected defaults ["surprisingly small"](https://ideas.repec.org/a/bla/jfinan/v56y2001i1p247-277.html){:target="_blank"}. The longest study, by Kay Giesecke and three co-authors, goes back to 1866 and finds spreads of [roughly twice the default losses](https://econpapers.repec.org/RePEc:eee:jfinec:v:102:y:2011:i:2:p:233-250){:target="_blank"}. Its data includes the railroad crisis of 1873 to 1875, when more than a third of the value of all corporate bonds went into default. The 26 years I use have nothing like it, so over a longer period defaults would probably cost more than my figure.

## Part of the Rest Pays for Bad Years

Why is the spread so much larger than the losses? Elton and his co-authors found two other reasons. One is tax, since US states tax the interest on corporate bonds and not the interest on Treasuries. The other is that what was left of the spread moved with the same forces that drive share prices. An investor who already owns shares wants extra pay for carrying more of that risk.

A fund shows what this meant in practice, since its return is what is left after every default, every sale and every cost. I use a high yield fund, which holds bonds rated below BBB or Baa. It was well ahead of a Treasury fund over 34 years, with one long stretch in which it wasn't:

{% capture code_funds %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# a high yield fund, a fund of Treasuries, the S&P 500, and a fund each of long investment grade bonds and
# long Treasuries, all with income reinvested
funds = Toolkit(
    ["VWEHX", "VFITX", "SPY", "VWESX", "VUSTX"],
    start_date="1991-01-01",
    end_date="2025-12-31",
    enforce_source="YahooFinance",
    benchmark_ticker=None,
)
prices = funds.get_historical_data(period="daily")["Adj Close"].astype(float)
prices.index = prices.index.astype(str)
monthly = prices.groupby(prices.index.str[:7]).last()

# 100 invested in December 1991, and the return a year
both = monthly.loc["1991-12":, ["VWEHX", "VFITX"]]
growth = both / both.iloc[0] * 100
a_year = (both.iloc[-1] / both.iloc[0]) ** (1 / 34) - 1

# how far high yield fell behind its best lead on Treasuries
lead = growth["VWEHX"] / growth["VFITX"]
behind = lead / lead.cummax() - 1

# the difference per calendar year, in years with falling and with rising shares
december = monthly[monthly.index.str.endswith("-12")]
yearly = december.pct_change(fill_method=None)
difference = (yearly["VWEHX"] - yearly["VFITX"]).loc["1992-12":]
shares = yearly["SPY"].dropna()
falling = difference[shares[shares < 0].index].mean()
rising = difference[shares[shares > 0].index].mean()

# long investment grade bonds against long Treasuries from December 1999, a year
long_bonds = monthly.loc["1999-12":, ["VWESX", "VUSTX"]]
long_a_year = (long_bonds.iloc[-1] / long_bonds.iloc[0]) ** (1 / 26) - 1
```
{% endcapture %}
{% include ft-chart.html id="csd-funds" src="/assets/data/article-charts.json" label="Growth of a high yield bond fund and a Treasury fund, 1991 to 2025" code=code_funds mcp="What were the yearly returns of the Vanguard High-Yield Corporate Fund (VWEHX) and the Vanguard Intermediate-Term Treasury Fund (VFITX) from 1992 to 2025?" %}**Over the whole period high yield earned about 2 points a year more than Treasuries, but in the ten years up to 2008 it fell far behind.**

At the low, late in 2008, the high yield fund had fallen 43% behind the Treasury fund, and it took until 2013 to make that up. An investor who started at the wrong moment waited more than fifteen years for the reward.

The bad stretches also came at the worst time. In the years since 1994 in which US shares lost money, high yield trailed Treasuries by about 12 points on average. Corporate bonds pay well, but they disappoint when the rest of the portfolio does too. Treasuries [often did the opposite](/articles/stock-bond-correlation) in those years.

Prices also fall long before companies fail. The high yield fund lost about a fifth of its value in 2008, a year before defaults reached their peak. My reading is that most of that loss came from buyers who wanted a higher yield. The money came back in 2009, even as defaults rose.

There is also the problem of the small portfolio. A bondholder wins a little on most bonds and loses a lot on a few. According to [a paper by Jeffery Amato and Eli Remolona](https://ideas.repec.org/a/bis/bisqtr/0312e.html){:target="_blank"} of the Bank for International Settlements it takes an extraordinarily large portfolio to spread that away. That leaves the chance that a portfolio has far more defaults than the average.

## A High Spread Was a Poor Forecast

If the spread were a forecast of defaults, a high spread in December would be followed by a bad year. To test this I use B companies, since BBB companies default too rarely:

{% capture code_timing %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import FixedIncome

# set a free FRED key in the FRED_API_KEY environment variable or as FixedIncome(..., fred_api_key="...")
fixedincome = FixedIncome(start_date="1999-01-01", end_date="2025-12-31")

# the Baa spread in December, moved to the year after
spread = fixedincome.get_moodys_corporate_bond_yields(period="monthly", spread=True, rounding=8)["Baa"]
spread.index = spread.index.astype(str)
december = pd.Series({int(month[:4]) + 1: value for month, value in spread.items() if month.endswith("-12")})

# the default rate of B companies in that year
defaults = fixedincome.get_default_rates(agency="S&P", rounding=8)["B"].astype(float)
defaults.index = defaults.index.astype(str).astype(int)

pairs = pd.DataFrame({"Spread": december, "Defaults": defaults}).dropna()
correlation = pairs["Spread"].corr(pairs["Defaults"])
without = pairs.drop([2001, 2002, 2009])
correlation_without = without["Spread"].corr(without["Defaults"])
```
{% endcapture %}
{% include ft-chart.html id="csd-timing" src="/assets/data/article-charts.json" label="Baa credit spread in December and the default rate of B companies in the next year" code=code_timing mcp="What was the spread of Moody's Baa corporate bonds over the 10-year US Treasury in December of every year from 1999 to 2024?" %}

**The spread only gave a warning before the big waves of defaults after the dot-com bust and in the financial crisis. Outside those years the link is so weak that it could simply be chance.**

The end of 1999 is the clearest miss. The spread was at its usual level, and in the year after almost 9% of the B companies defaulted. The 150-year study found the same in its own data, where share prices said more about coming defaults than spreads did.

## Where the Comparison Misleads

The first trap is to call everything that is left after defaults profit. Defaults took about 0.2 of the 2.5 points, but this test can't say how the rest is split between tax, the right of companies to repay early, the cost of trading and pay for risk. A fund of good-quality long corporate bonds gives an idea of what reaches an investor. From 1999 to 2025 it earned about one point a year more than a fund of long Treasuries, less than half of the Baa spread. It owns somewhat safer bonds than Baa and has costs, so the two aren't fully comparable.

The second is the period. The years from 2000 to 2025 had two large waves of defaults, and central banks stepped in fast in 2008 and 2020. Over 150 years defaults took a much larger share of the spread.

The third is the average itself. A loss of 0.2 points a year sounds like a small fee, but usually nothing happens for years and then a few bonds lose most of their value.

## What This Means for a Credit Portfolio

Lower ratings paid more and lost more, as the textbook says. For a holder of investment grade bonds, defaults were the smaller problem in these years and the fall in prices in bad years the larger one. The question I would ask is whether a portfolio can hold on to its corporate bonds in a year when shares fall. The high yield fund had made up most of its 2008 loss a year later, but that only helped the holders who hadn't sold.

In a risk model credit therefore belongs next to equity. Treating it as a bond with a small expected loss gets the average right but misses 2008. In a scenario the spread itself has to move, as it did from 1.7 points at the end of 2006 to 6.0 two years later.

At the end of 2025 the spread was 1.8 points, enough to cover about 3% of the Baa companies defaulting every year at the same recovery. BBB companies never came near that in these 26 years, while B companies reached it on average. For BBB the spread was still far above the expected losses, and for a portfolio of B bonds a spread that size would have been too thin.

### Data and method

**Source:** Moody's Aaa and Baa yields and the 10-year Treasury yield from FRED, which also publishes [the spread between them](https://fred.stlouisfed.org/series/BAA10Y){:target="_blank"}, monthly averages, 1919 and 1953 to 2025. The [credit spread of Gilchrist and Zakrajšek](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html){:target="_blank"} from the Federal Reserve Board, 1973 to 2025. Default rates and rating changes of S&P corporate ratings from CEREP, the register of the European supervisor ESMA, 2000 to 2025. Fund prices from Yahoo Finance.

**How the series is built:** a default rate is the share of the ratings at the start of a year that defaulted within it. The ratings in the register are a part of S&P's worldwide ratings, so the figures differ from those in S&P's own yearly study.

**What I did to it:** for the ten-year losses I chained the yearly tables of rating changes, with the default rate of that year as the last step. Ratings that were withdrawn are left out. I turned the share that defaulted over ten years into a loss a year, with a recovery of 40%. The table that the register gives for ten years at once isn't used, because it misses companies whose rating was withdrawn or renewed after a default.

**Limits:** there are 26 years of defaults with two large waves, and the seventeen periods of ten years overlap. The chain assumes that only the rating of the moment counts, while in reality a company that was just downgraded is more likely to be downgraded again. The spreads of high yield bonds per rating are only public for the last few years, and that is why the high yield test uses a fund.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets in its [fixed income module](/projects/financetoolkit/docs/fixedincome). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Edwin Elton, Martin Gruber, Deepak Agrawal and Christopher Mann, [Explaining the Rate Spread on Corporate Bonds](https://archive.nyu.edu/bitstream/2451/27237/2/wpa99082.pdf){:target="_blank"} (Journal of Finance, 2001, working paper version). Kay Giesecke, Francis Longstaff, Stephen Schaefer and Ilya Strebulaev, [Corporate Bond Default Risk: A 150-Year Perspective](https://econpapers.repec.org/RePEc:eee:jfinec:v:102:y:2011:i:2:p:233-250){:target="_blank"} (Journal of Financial Economics, 2011). Edward Altman, [Measuring Corporate Bond Mortality and Performance](https://casact.org/abstract/measuring-corporate-bond-mortality-and-performance){:target="_blank"} (Journal of Finance, 1989), which follows bonds from their issue the way an actuary follows lives.

{% include ft-charts-script.html %}
