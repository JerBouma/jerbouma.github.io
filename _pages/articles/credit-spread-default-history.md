---
title: "Credit Spreads and Defaults: What Corporate Bonds Paid"
seo_title: "Credit Spread and Default History: What Corporate Bonds Paid"
date: 2027-09-16 15:00:00 +0200
last_modified_at: 2027-09-16
permalink: /articles/credit-spread-default-history
excerpt: "Baa bonds paid 2.5 percentage points a year more than US Treasuries between 2000 and 2025, and defaults took about 0.2 points. Part of the rest is pay for bad years, such as those up to 2008, when high yield bonds fell 43% behind Treasuries."
description: "Credit spread and default history: Baa bonds paid 2.5 points a year over Treasuries from 2000 to 2025, and defaults cost about 0.2. What the rest pays for."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Companies pay more to borrow than the US government because they can fail. The extra yield was much larger than the cost of those failures, and holders had to sit through bad years to earn it."
key_points:
  - "From 2000 to 2025 Moody's Baa bonds yielded 2.5 percentage points more than the 10-year Treasury on average. In an average year 0.11% of the BBB companies defaulted, against 3.0% of the B companies and 25% of those rated CCC."
  - "For a BBB company followed for ten years, defaults cost about 0.2 points a year. In the worst ten years, from 2000 to 2009, it was 0.4 points, a fifth of the spread at the start."
  - "A high yield fund earned 6.7% a year from 1991 to 2025 and a Treasury fund 4.5%. The high yield fund fell 43% behind between 1998 and 2008, and it needed until October 2013 to catch up."
cover:
  image: /assets/images/articles/credit-spread-default-history/cover.jpg
  alt: "Painting of a farming family in their kitchen, with the father holding his head at the table, while a bailiff stands with a paper in his hand and a clerk on the bed writes down their belongings."
  credit: "Sir David Wilkie, Distraining for Rent, 1815, National Galleries of Scotland, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Sir_David_Wilkie_-_Distraining_for_Rent_-_Google_Art_Project.jpg"
  position: "50% 70%"
  creator: "Sir David Wilkie"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between 2000 and 2025 a company with a Baa rating, the lowest that still counts as investment grade, paid 2.5 percentage points a year more than the US government on its long-term debt. Of the companies with the same rating at S&P, about one in 900 defaulted in an average year.

Is that extra yield, the credit spread, a fair price for the risk of default? Defaults took only a small part of it, about 0.2 points a year. A good part of the rest is pay for the years in which many companies get into trouble at once, when corporate bonds fall together with shares.

So the spread is a reward for a real risk, and lower ratings paid more because they did lose more. I compare Moody's corporate bond yields from 1919, the defaults of companies rated by S&P from 2000 and the returns of two bond funds from 1991, all up to December 2025. Interest rate risk is left out as much as possible, since it has [its own premium](/articles/bond-term-premium-history).

## The Spread Went From 0.3 Points to 6.0

In February 1966 a Baa company paid 0.3 points more than the government for long-term money. In December 2008, three months after the bankruptcy of Lehman Brothers, it was 6.0 points:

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
{% include ft-chart.html id="csd-spread" src="/assets/data/article-charts.json" label="Credit spreads of US corporate bonds, 1919 to 2025" code=code_spread mcp="What was the spread of Moody's Baa corporate bonds over the 10-year US Treasury every month from 1953 to 2025, and in which months was it at its lowest and highest?" %}

**The average spread was 1.9 points since 1953 and 2.5 points since 2000.** In December 2025 it was 1.8 points, close to the long average.

Not all of this is about credit. The bonds in Moody's average run longer than ten years, and many can be repaid early by the company, for which a buyer wants to be paid as well. The other two tabs remove most of that. Over Aaa bonds, which are also long, Baa bonds paid 1.0 point more since 2000. When every bond is put next to a Treasury with the same payments, the average was 2.2 points, although that series also includes high yield bonds.

The second tab also shows that 2008 wasn't the record by every measure. In May 1932 Baa bonds paid 5.6 points more than Aaa bonds, against 3.4 in December 2008.

## Defaults Are Rare Until the Rating Drops

A rating orders companies by their chance of default. If the order holds, each step down should show more defaults, and it does:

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
{% include ft-chart.html id="csd-defaults" src="/assets/data/article-charts.json" label="Default rates of companies by S&P rating, 2000 to 2025" code=code_defaults mcp="What were the one-year default rates of companies rated A, BBB, BB, B and CCC by S&P in 2008, 2009 and 2010?" %}

**In an average year 0.11% of the BBB companies defaulted, 3.0% of the B companies and 25% of the CCC companies.** BBB is S&P's name for what Moody's calls Baa. In 15 of the 26 years not one of them defaulted.

The average says little about a single year for the lower ratings. Of the B companies 11.7% defaulted in 2009, while in half of the years it was 1.6% or less. Somebody who bought B bonds after a few quiet years would have had a wrong idea of what can happen.

A default doesn't take everything. Bondholders usually get part of their money back, and 40% is the customary assumption. With that recovery more than 4% of the Baa companies would have to default every year before the losses use up a spread of 2.5 points. That is above the average of the B companies, two full steps down the scale.

## Ten Years of Defaults Cost About 0.2 Points a Year

The default rate of one year flatters a BBB bond. Companies often slide to a lower rating first and fail from there, and by then they aren't counted as BBB anymore. A better test follows the company for ten years through every change in its rating, and sets the loss next to the spread at the start:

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
{% include ft-chart.html id="csd-loss" src="/assets/data/article-charts.json" label="Baa credit spread and the yearly default loss over the next ten years" code=code_loss mcp="What share of the companies that S&P rated BBB at the start of 2009 was upgraded, downgraded or in default at the end of that year?" %}

**Over ten years defaults took about 0.2 points a year, less than a tenth of the spread on average.** The worst start was in 2000. Of the BBB companies of that year 6.6% had defaulted by the end of 2009, which cost 0.4 points a year from a spread of 1.9.

The recovery hardly changes this. If bondholders had lost everything in every default, the average loss would have gone from 0.17 to 0.28 points. Against the smaller spread over Aaa bonds, of 1.0 point, the loss still leaves most of it.

Other researchers got the same kind of result. In 2001 Edwin Elton, Martin Gruber and two co-authors called the part of expected default ["surprisingly small"](https://ideas.repec.org/a/bla/jfinan/v56y2001i1p247-277.html){:target="_blank"}. Jeffery Amato and Eli Remolona of the Bank for International Settlements came to a spread of [about four times](https://www.bis.org/publ/work190.htm){:target="_blank"} the expected loss for Baa bonds.

The longest study gives the lowest multiple. Kay Giesecke and three co-authors went back to 1866 and found spreads of [roughly twice the default losses](https://econpapers.repec.org/RePEc:eee:jfinec:v:102:y:2011:i:2:p:233-250){:target="_blank"}. Their data includes the years 1873 to 1875, when a railroad crisis brought 36% of the value of all corporate bonds into default. The 26 years in my test have nothing like it, so the loss of 0.2 points is probably on the low side for a longer future.

## Part of the Rest Pays for Bad Years

Why is the spread so much larger than the losses? Elton and his co-authors found two reasons next to default. Interest on corporate bonds is taxed by US states and interest on Treasuries isn't. What remains moved with the same factors that drive share prices, and an investor who already owns shares wants to be paid for more of that.

A fund shows what this meant in practice, since its return is after every default, every sale and every cost. High yield is the name for bonds rated below BBB or Baa. Over 34 years they were well ahead of Treasuries, with a long stretch in which they weren't:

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
{% include ft-chart.html id="csd-funds" src="/assets/data/article-charts.json" label="Growth of a high yield bond fund and a Treasury fund, 1991 to 2025" code=code_funds mcp="What were the yearly returns of the Vanguard High-Yield Corporate Fund (VWEHX) and the Vanguard Intermediate-Term Treasury Fund (VFITX) from 1992 to 2025?" %}

**The high yield fund earned 6.7% a year and the Treasury fund 4.5%, but between March 1998 and November 2008 high yield fell 43% behind.** It had made that up again in October 2013. An investor who started at the wrong moment waited more than fifteen years for the reward.

The timing of the bad years makes it worse. In the six calendar years since 1994 in which US shares lost money, high yield trailed Treasuries by 11.6 points on average. In the 26 other years it was 5.2 points ahead. Corporate bonds pay well, and they disappoint when the rest of the portfolio does too. Treasuries [often did the opposite](/articles/stock-bond-correlation) in those years.

Prices also fall long before companies fail. The high yield fund lost 21% in 2008, a year in which 4.0% of the B companies defaulted. My reading is that most of that loss came from buyers who wanted a higher yield, and it came back in 2009 with a return of 39%, while the defaults rose to 11.7%.

There is also the problem of the small portfolio. A bondholder wins a little on most bonds and loses a lot on a few. According to [another paper by Amato and Remolona](https://ideas.repec.org/a/bis/bisqtr/0312e.html){:target="_blank"} it takes an extraordinarily large portfolio to diversify that away. Spreading over many companies does help, and what is left is the chance that a portfolio has far more defaults than the average.

## A High Spread Was a Poor Forecast

If the spread were a forecast of defaults, it would be high in December and followed by a bad year. This compares the two, with the default rate of B companies, as BBB has too few defaults for it:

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

**The spread pointed in the right direction in 2001, 2002 and 2009, and without those three years the link is so weak that it could simply be chance.** December 1999 is the clearest miss. The spread was 1.9 points, the average since 1953, and 8.7% of the B companies defaulted in the year after. It also goes wrong the other way, as the spread of 3.3 points at the end of 2011 was followed by a quiet 2012.

The 150-year study reports the same about its own data: spreads were not among the strong predictors of default rates. Share prices did better there.

## Where the Comparison Misleads

The first trap is to call the whole difference profit. The test says that 0.2 of the 2.5 points went to defaults, and it can't say how the other 2.3 are divided between tax, the right of companies to repay early, the cost of trading and pay for risk. An index of Baa bonds also has to sell the ones that are downgraded, after the price has fallen.

A fund with good-quality long corporate bonds earned 5.6% a year from 1999 to 2025, against 4.6% for a fund with long Treasuries. That is a lead of about one point, less than half of the Baa spread. The fund owns somewhat safer bonds than Baa and has costs, so the two aren't fully comparable, but it gives an idea of what arrives.

The second is the period. The years from 2000 to 2025 had two waves of defaults and fast help from central banks in 2008 and 2020. The study from 1866 arrives at twice the losses, where I find more than ten times.

The third is the average itself. A loss of 0.2 points a year sounds like a small fee. Usually nothing happens for years and then a few bonds lose most of their value.

## What This Means for a Credit Portfolio

Lower ratings paid more and lost more, as the textbook says. For a holder of investment grade bonds defaults were the smaller problem in these years, and the price on the way the larger one. The question I would ask is whether the portfolio can hold its corporate bonds in a year when shares fall. The high yield fund that fell 21% in 2008 made most of it good a year later, and that only helped the holders who hadn't sold.

In a risk model credit therefore belongs next to equity. Treating it as a bond with a small expected loss gives the right average and misses 2008. A scenario needs the spread itself to move, with a step like that from 1.7 points at the end of 2006 to 6.0 two years later.

In December 2025 the spread was 1.8 points, which leaves room for a default rate of 2.9% a year at the same recovery. BBB companies never came near that in these 26 years, and B companies did so on average. For BBB the spread was still far above the expected losses, and for a portfolio of B bonds a spread of that size would have been too thin.

### Data and method

**Source:** Moody's Aaa and Baa yields and the 10-year Treasury yield from FRED, which also publishes [the spread between them](https://fred.stlouisfed.org/series/BAA10Y){:target="_blank"}, monthly averages, 1919 and 1953 to 2025. The [credit spread of Gilchrist and Zakrajšek](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html){:target="_blank"} from the Federal Reserve Board, 1973 to 2025. Default rates and rating changes of S&P corporate ratings from CEREP, the register of the European supervisor ESMA, 2000 to 2025. Fund prices from Yahoo Finance.

**How the series is built:** a default rate is the share of the ratings at the start of a year that defaulted within it. The ratings in the register are a part of S&P's worldwide ratings, so the figures differ from those in S&P's own yearly study.

**What I did to it:** for the ten-year losses I chained the yearly tables of rating changes, with the default rate of that year as the last step. Ratings that were withdrawn are left out. The share of defaults over ten years becomes a loss a year with a recovery of 40%. The table that the register gives for ten years at once isn't used, because it misses companies whose rating was withdrawn or renewed after a default.

**Limits:** there are 26 years of defaults with two large waves, and the seventeen periods of ten years overlap. The chain assumes that only the rating of the moment counts, while in reality a company that was just downgraded is more likely to be downgraded again. The spreads of high yield bonds per rating are only public for the last few years, and that is why the high yield test uses a fund.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets in its [fixed income module](/projects/financetoolkit/docs/fixedincome). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Edwin Elton, Martin Gruber, Deepak Agrawal and Christopher Mann, [Explaining the Rate Spread on Corporate Bonds](https://archive.nyu.edu/bitstream/2451/27237/2/wpa99082.pdf){:target="_blank"} (Journal of Finance, 2001, working paper version). Kay Giesecke, Francis Longstaff, Stephen Schaefer and Ilya Strebulaev, [Corporate Bond Default Risk: A 150-Year Perspective](https://econpapers.repec.org/RePEc:eee:jfinec:v:102:y:2011:i:2:p:233-250){:target="_blank"} (Journal of Financial Economics, 2011). Edward Altman, [Measuring Corporate Bond Mortality and Performance](https://casact.org/abstract/measuring-corporate-bond-mortality-and-performance){:target="_blank"} (Journal of Finance, 1989), which follows bonds from their issue the way an actuary follows lives.

{% include ft-charts-script.html %}
