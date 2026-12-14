---
title: "The 4% Rule Tested on US Data From 1871 to 2025"
seo_title: "4% Rule History: Withdrawal Rates, 1871 to 2025"
date: 2027-07-01 15:00:00 +0200
last_modified_at: 2027-07-01
permalink: /articles/four-percent-rule
excerpt: "A 4% withdrawal plan lasted 30 years from 96.3% of US starting months between 1871 and 1995. Every plan that failed started between January 1964 and May 1969."
description: "The 4% rule tested on US data from 1871 to 2025: it lasted 30 years in 96.3% of starts, failed only for starts in the 1960s, and did worse abroad."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The best-known number in retirement planning rests on one country and, for its worst case, on one decade. Inflation did the damage, and a crash on its own didn't."
key_points:
  - "With half in US shares and half in ten-year bonds, a first withdrawal of 4%, raised with inflation, lasted 30 years from 96.3% of 1,500 starting months between 1871 and 1995. The lowest rate that lasted was 3.6%, from May 1965."
  - "The first ten years explained 76.3% of the differences between starting months and the last twenty 2.4%. With its thirty yearly returns in reverse order, the May 1965 plan could have paid 7.1%."
  - "Across 16 markets a 4% plan lasted from 67.6% of starting years, and each of the 16 had at least one starting year in which it failed. A cost of 1% a year cut the US figure to 84.9%."
cover:
  image: /assets/images/articles/four-percent-rule/cover.jpg
  alt: "Impressionist painting of two large conical stacks of wheat in a field in warm evening light, with trees, farmhouses and low hills behind them."
  credit: "Stacks of Wheat (End of Summer), Claude Monet, 1890 to 1891, public domain (Art Institute of Chicago, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Claude_Monet_-_Stacks_of_Wheat_(End_of_Summer)_-_1985.1103_-_Art_Institute_of_Chicago.jpg"
  position: "50% 50%"
  creator: "Claude Monet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A retiree who started in May 1965 and took 4% a year from a portfolio of US shares and bonds ran out of money after 24 years. Someone who did the same in September 1929, right before the crash, was still paid after 30 years and had a third of the money left.

How much can be taken from a portfolio each year without running out? From 1871 to 2025 a first withdrawal of 4%, raised with inflation every year, lasted 30 years from 96.3% of starting months in the United States. The number matters to anyone who pays an income out of invested money, because the same sum read the other way says how much capital that income needs. I use Robert Shiller's monthly US data from January 1871 to December 2025 and the yearly returns of 16 markets from 1871 to 2020, where that database ends. The test shows what these plans would have paid in the past, before taxes and, except where I say so, before costs. It can't give the odds for the next 30 years.

## Every Failure Started Between 1964 and 1969

The rule comes from William Bengen, a financial planner, in [Determining Withdrawal Rates Using Historical Data](https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf){:target="_blank"} (Journal of Financial Planning, 1994). He went through US returns from 1926 with half in shares and half in intermediate-term government bonds. A first withdrawal of 4%, followed by the same amount plus inflation, "should be safe", he wrote, because "in no past case has it caused a portfolio to be exhausted before 33 years". The 4% applies to the starting value only. After that the portfolio can double or halve and the withdrawal just follows prices.

The same test can be run on 55 more years of history, and for every month instead of every year. For each starting month, the highest first withdrawal that could be kept up for 30 years:

{% capture code_rate %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# real value of US shares, and of a ten-year bond bought at par and rolled every month
shares = shiller["Real Total Return Price"].to_numpy()
prices = shiller["Consumer Price Index"]
before, now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + now / 12) ** -119
bond = (before / now) * (1 - discount) + discount + before / 12 - 1
bonds = ((1 + bond.fillna(0)).cumprod() / prices).to_numpy()


def growth(weight, years=30):
    """Real yearly growth of the mix: a row per starting month, a column per year."""
    i = np.arange(len(shares) - 12 * years)
    return np.column_stack([
        weight * shares[i + 12 * k + 12] / shares[i + 12 * k] + (1 - weight) * bonds[i + 12 * k + 12] / bonds[i + 12 * k]
        for k in range(years)
    ])


def highest_rate(paths):
    """Highest first withdrawal that lasts, with withdrawals at the start of each year."""
    earlier = np.column_stack([np.ones(len(paths)), paths.cumprod(axis=1)[:, :-1]])
    return pd.Series(1 / (1 / earlier).sum(axis=1), index=shiller.index[: len(paths)])


paths = growth(0.5)
highest = highest_rate(paths)
share_that_lasted = (highest >= 0.04).mean()
failed = highest[highest < 0.04]

# valuation at the start, in five groups of the same size
cape = shiller["CAPE"].reindex(highest.index).dropna()
by_cape = highest[cape.index].groupby(pd.qcut(cape, 5)).agg(["min", "median"])


def follow(path, start, skip_raises=False):
    """End value and last withdrawal of a 4% plan, in money of the starting month."""
    i, left, spend = shiller.index.get_loc(start), 1.0, 0.04
    for k, g in enumerate(path):
        left = max(left - spend, 0) * g
        inflation = prices.iloc[i + 12 * k + 12] / prices.iloc[i + 12 * k]
        if skip_raises and g * inflation < 1 < inflation and k < 29:
            spend /= inflation
    return left, spend


end_value = pd.Series([follow(p, start)[0] for p, start in zip(paths, highest.index)])
last_withdrawal = pd.Series([follow(p, start, skip_raises=True)[1] for p, start in zip(paths, highest.index)])
```
{% endcapture %}
{% include ft-chart.html id="fpr-rate" src="/assets/data/article-charts.json" label="Highest first withdrawal that lasted 30 years from a portfolio of half US shares and half ten-year bonds, by starting month, 1871 to 1995" code=code_rate mcp="Using Robert Shiller's US stock market data, what were the CAPE, the long interest rate and the consumer price index in January 1929, May 1965, July 1982 and December 1995?" %}

**A 4% plan lasted from 96.3% of the 1,500 starting months, and all 56 failures started between January 1964 and May 1969.** The worst month was May 1965, when 3.6% was the most the portfolio could bear. Half of all starting months supported 6.0% or more, and July 1982 supported 11.3%. The rule is therefore set by the worst few years of the record and says little about a typical retirement.

The figure is close to the best-known follow-up, the Trinity study of Philip Cooley, Carl Hubbard and Daniel Walz, [Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable](https://www.aaii.com/files/pdf/6794_retirement-savings-choosing-a-withdrawal-rate-that-is-sustainable.pdf){:target="_blank"} (AAII Journal, 1998). They found 95% for the same rate, horizon and mix from 1926 to 1995, with corporate bonds instead of government bonds. The years from 1871 to 1925, which neither study had, contain no failure at all.

## Inflation Did More Damage Than the Crash

Why did 1965 fail and 1929 survive? Shares don't explain it. Ten years after the start they had lost 13.3% after inflation in the 1929 plan and 16.7% in the 1965 plan, which isn't far apart. The other half of the portfolio and the size of the withdrawals do:

{% capture code_plans %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# real value of US shares, and of a ten-year bond bought at par and rolled every month
shares = shiller["Real Total Return Price"].to_numpy()
prices = shiller["Consumer Price Index"]
before, now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + now / 12) ** -119
bond = (before / now) * (1 - discount) + discount + before / 12 - 1
bonds = ((1 + bond.fillna(0)).cumprod() / prices).to_numpy()


def growth(weight, years=30):
    """Real yearly growth of the mix: a row per starting month, a column per year."""
    i = np.arange(len(shares) - 12 * years)
    return np.column_stack([
        weight * shares[i + 12 * k + 12] / shares[i + 12 * k] + (1 - weight) * bonds[i + 12 * k + 12] / bonds[i + 12 * k]
        for k in range(years)
    ])


def highest_rate(paths):
    """Highest first withdrawal that lasts, with withdrawals at the start of each year."""
    earlier = np.column_stack([np.ones(len(paths)), paths.cumprod(axis=1)[:, :-1]])
    return pd.Series(1 / (1 / earlier).sum(axis=1), index=shiller.index[: len(paths)])


balances, withdrawals = {}, {}
for start in ("1929-09", "1965-05", "2000-01"):
    i = shiller.index.get_loc(start)
    years = min(30, (len(shares) - 1 - i) // 12)
    left, balances[start], withdrawals[start] = 100.0, [100.0], []
    for k in range(years):
        a, b = i + 12 * k, i + 12 * k + 12
        withdrawals[start].append(4 * prices.iloc[a] / prices.iloc[i])
        left = max(left - 4, 0) * (shares[b] / shares[a] + bonds[b] / bonds[a]) / 2
        balances[start].append(left)

# how much of the differences between starts the first ten and the last twenty years explain
paths = growth(0.5)
highest = highest_rate(paths)
first_ten = np.corrcoef(highest, np.log(paths[:, :10]).mean(axis=1))[0, 1] ** 2
last_twenty = np.corrcoef(highest, np.log(paths[:, 10:]).mean(axis=1))[0, 1] ** 2

# the same thirty returns in reverse order
may_1965 = paths[[shiller.index.get_loc("1965-05")]]
in_reverse = highest_rate(may_1965[:, ::-1])
```
{% endcapture %}
{% include ft-chart.html id="fpr-plans" src="/assets/data/article-charts.json" label="Balance after inflation and yearly withdrawal of a 4 percent plan started in September 1929, May 1965 and January 2000" code=code_plans mcp="Using Robert Shiller's US stock market data, what were the real total return price and the consumer price index in September 1929, September 1939, May 1965 and May 1975?" %}

**By the sixteenth withdrawal the 1965 plan paid out $10.42 a year for every $4 at the start, and the 1929 plan $4.09.** Consumer prices fell after 1929, so the withdrawals shrank while the portfolio was at its lowest. And falling interest rates lifted the bonds, which gained 81.9% after inflation in ten years. After 1965 inflation picked up for more than a decade, rates rose with it, and the bonds lost 18.1%. Both halves of the portfolio shrank while the bill grew. Bengen saw this as well: it is "not a deflationary period like the Depression that is to be truly feared".

The order of the returns matters as much as their average. Over the full 30 years, the 1965 portfolio returned 3.5% a year after inflation and the 1929 one 3.8%. If the 1965 returns had come in reverse order, with the good 1980s and 1990s first, the same portfolio could have paid 7.1% instead of 3.6%. Over all starting months, the average return of the first ten years explains 76.3% of the differences in the highest rate, and that of the last twenty years 2.4%. By the time the good years come, a portfolio that was drained early has little left to grow. [US shares rarely lost money over twenty years](/articles/time-diversification), but that is the result for someone who leaves the money alone. A retiree takes some of it out every year, also when prices are low.

The plan from January 2000 is the hard test after Bengen's article, since it started close to the peak of the dot-com boom and met two large falls in its first ten years. In January 2025, after 25 withdrawals, it had 70.5% of the starting amount left after inflation. Shares had done worse in its first decade than in either of the other two plans. But inflation was low and the bonds gained 50.9%.

## Half in Shares Was Enough

The bonds that failed in 1965 raise the question of whether a retiree should hold them at all. The share of starting months in which the money lasted, for different first withdrawals and three mixes:

{% capture code_mix %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# real value of US shares, and of a ten-year bond bought at par and rolled every month
shares = shiller["Real Total Return Price"].to_numpy()
prices = shiller["Consumer Price Index"]
before, now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + now / 12) ** -119
bond = (before / now) * (1 - discount) + discount + before / 12 - 1
bonds = ((1 + bond.fillna(0)).cumprod() / prices).to_numpy()


def growth(weight, years=30):
    """Real yearly growth of the mix: a row per starting month, a column per year."""
    i = np.arange(len(shares) - 12 * years)
    return np.column_stack([
        weight * shares[i + 12 * k + 12] / shares[i + 12 * k] + (1 - weight) * bonds[i + 12 * k + 12] / bonds[i + 12 * k]
        for k in range(years)
    ])


def highest_rate(paths):
    """Highest first withdrawal that lasts, with withdrawals at the start of each year."""
    earlier = np.column_stack([np.ones(len(paths)), paths.cumprod(axis=1)[:, :-1]])
    return pd.Series(1 / (1 / earlier).sum(axis=1), index=shiller.index[: len(paths)])


rates = np.arange(0.03, 0.0701, 0.005)
lasted = pd.DataFrame({
    f"{100 * weight:.0f}% shares": [(highest_rate(growth(weight)) >= rate - 1e-12).mean() for rate in rates] for weight in (0.25, 0.5, 0.75)
}, index=rates)
lowest = {weight: highest_rate(growth(weight)).min() for weight in (0, 0.25, 0.5, 0.75, 1)}

# sensitivity: a yearly cost of 1%, a plan of 40 years, and no starts from 1964 to 1969
after_costs = highest_rate(growth(0.5) * 0.99)
forty_years = highest_rate(growth(0.5, years=40))
half = highest_rate(growth(0.5))
without_1960s = half[~half.index.str[:4].isin([str(year) for year in range(1964, 1970)])]
```
{% endcapture %}
{% include ft-chart.html id="fpr-mix" src="/assets/data/article-charts.json" label="Share of 30-year plans that lasted by first withdrawal, for portfolios with 25, 50 and 75 percent in US shares, 1871 to 2025" code=code_mix mcp="Using Robert Shiller's US stock market data, what were the real total return price and the long interest rate in May of each year from 1965 to 1975?" %}

**At 4%, moving from half to three quarters in shares raised the share of plans that lasted from 96.3% to 97.2%.** Going down to a quarter in shares cut it to 83.5%. Bengen advised between 50% and 75% in shares, and the longer record gives the same answer. In that range the choice hardly changes the safe rate. With nothing but shares 4% lasted about as often, but the worst start moves to September 1929 and the lowest rate falls to 3.1%. So spreading the money over shares and bonds did help in the worst case, even with the bond losses after 1965.

The first withdrawal matters far more than the mix. At half in shares, 5% lasted from 70.5% of starting months and 6% from 50.3%. Each extra percentage point near 4% looks small on paper, but it is a quarter more spending, every year, from the same money.

## 4% Failed at Some Point in All 16 Markets

All of this is one country, and one with an unusually good century behind it. Wade Pfau made that point in [An International Perspective on Safe Withdrawal Rates](https://www.financialplanningassociation.org/sites/default/files/2021-10/DEC10%20JFP%20Pfau%20PDF.pdf){:target="_blank"} (Journal of Financial Planning, 2010), where an even split between shares and bonds at 4% failed at some point in all 17 countries he studied. The Macrohistory Database allows the same check with other data, for 16 markets and their own government bonds:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns after inflation in 16 countries, used under the database's non-commercial licence
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
bonds = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True).astype(float)
mix = 1 + (equity + bonds) / 2
mix.index = [int(str(year)[:4]) for year in mix.index]

highest = {}
for country in mix:
    highest[country] = {}
    for year in mix.index[:-29]:
        path = mix[country].loc[year : year + 29].to_numpy()
        if not np.isnan(path).any():
            highest[country][year] = 1 / (1 / np.r_[1, path.cumprod()[:-1]]).sum()

highest = pd.DataFrame(highest)
lasted = ((highest >= 0.04).sum() / highest.notna().sum()).sort_values(ascending=False)
lowest = highest.min().sort_values(ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="fpr-markets" src="/assets/data/article-charts.json" label="Share of starting years in which a 4 percent plan lasted 30 years and the lowest rate that lasted in 16 markets, 1871 to 2020" code=code_markets mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly returns after inflation on equity and on bonds in the United States and France from 1943 to 1950?" %}

**A 4% plan lasted from 67.6% of the 1,588 starting years, against 94.2% in the United States.** In no country did it last from every starting year. Denmark came closest, with a lowest rate of 3.9%. In France the rule failed in most starting years, and from 1943 the most a plan could pay for 30 years was 0.3%, because in the ten years that followed both its shares and its bonds lost more than 90% after inflation.

The wars explain part of the gap, but not all of it. For starts from 1946 on, the 4% plan lasted from 75.1% of the years. Spain and Portugal have their worst start in 1974, and Australia in 1970, the same inflation decade that hurt the American plans. A US investor who reads 96.3% as the odds for the next 30 years assumes that the next 30 years will look like the American past, and the other 15 markets show how much rests on that.

## One Episode and No Costs

The 96.3% looks more solid than it is. The starting months overlap, and the 155 years of data hold only five separate periods of 30 years. All 56 failures belong to the same inflation. Without the starts from 1964 to 1969, the lowest rate that lasted goes from 3.6% to 4.0% and no plan fails. So the difference between a rule that always worked and one that sometimes didn't is a single episode.

The plan also pays no costs. A yearly cost of 1% of the portfolio, for funds and advice together, lowers the worst case to 3.2% and the share of plans that lasted to 84.9%. Retirements longer than 30 years have about the same effect: over 40 years, 4% lasted from 86.8% of starting months.

The third assumption is the bond. I use a ten-year bond, and Bengen used intermediate-term ones, which lost less when rates rose. With a five-year bond at the same yield the worst case becomes 3.9%, and with a two-year bond 4.1%, at which point 4% never failed. This probably explains a good part of the gap between his 33 years and my 24. It also shows how thin the margin is: the same rule passes or fails on the maturity of half the portfolio.

## What This Means for a Retirement Income Plan

The 4% rule describes the worst American case before costs, rounded up a little. As a starting point for how much capital an income needs, it holds up reasonably well. As a promise it doesn't, since 1% in costs or a history like that of most other countries is enough to break it. A plan that has to survive the 1960s after costs of 1% starts at 3.2%, which takes 31 times the yearly income instead of 25.

The rule is also wasteful in most cases. The median 4% plan ended its 30 years with as much as it started with, after inflation, and a third of them ended with at least twice as much. Few people would spend that way for 30 years without looking at the balance. One simple change would have been to skip the inflation raise after a year in which the portfolio lost money. With that change the 4% plan lasted from every starting month. The price is a lower income: in the median plan the last withdrawal was worth 3.0% of the starting amount instead of 4%, so a quarter of the spending power went.

The starting valuation gives some warning. In the most expensive fifth of months, with Shiller's cyclically adjusted P/E (CAPE) above 18.8, the median highest rate was 4.5%, against 8.0% in the cheapest fifth, and all failures were in that expensive group. The signal isn't precise. Starts from 1992 to 1995 had about the same CAPE as those of the late 1960s, or a higher one, and could have paid 6.7% or more, in line with [what CAPE says about the next ten years](/articles/cape-ratio-predictive-power).

For anyone who monitors such a plan, the first ten years are the ones to watch, and inflation deserves as much attention as share prices. The number to follow is the withdrawal as a share of what is left in the portfolio. In the May 1965 plan that went from 4% to 8.1% in ten years, with 20 years to go, and the cause was visible in the price index long before the money ran out.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price of the S&P Composite index, the long interest rate, consumer prices and CAPE. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds after inflation for 16 countries, 1871 to 2020 (its last year), used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes, with dividends reinvested. The long interest rate is the yield on ten-year US government bonds, with older long-term government yields before 1953.

**What I did to it:** the bond return is that of a ten-year bond bought at par at the yield of the month and sold a month later at the new yield. All returns are after consumer prices, so a constant real withdrawal is a fixed amount. Each plan has 30 withdrawals at the start of the year and goes back to its mix once a year. The highest rate is one divided by the sum of the inverse growth factors up to each withdrawal. A plan lasts when all 30 withdrawals are paid in full. The other maturities use the ten-year yield. For the 16 markets the starts are calendar years, and only periods without a missing year count.

**Limits:** no taxes, and no trading costs except where stated. Monthly averages smooth the share prices a little. The bond is a calculation from yields, and its yield before 1953 comes from other sources than after. Years with closed markets are missing from the 16 countries, so their worst cases are probably too mild. The plan starting in January 2000 covers 25 of its 30 years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** William Bengen, [Determining Withdrawal Rates Using Historical Data](https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf){:target="_blank"} (Journal of Financial Planning, 1994, reprinted in 2004). Philip Cooley, Carl Hubbard and Daniel Walz, [Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable](https://www.aaii.com/files/pdf/6794_retirement-savings-choosing-a-withdrawal-rate-that-is-sustainable.pdf){:target="_blank"} (AAII Journal, 1998). Wade Pfau, [An International Perspective on Safe Withdrawal Rates: The Demise of the 4 Percent Rule?](https://www.financialplanningassociation.org/sites/default/files/2021-10/DEC10%20JFP%20Pfau%20PDF.pdf){:target="_blank"} (Journal of Financial Planning, 2010).

{% include ft-charts-script.html %}
