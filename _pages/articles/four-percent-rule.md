---
title: "The 4% Rule Tested on US Data From 1871 to 2025"
seo_title: "4% Rule History: Withdrawal Rates, 1871 to 2025"
date: 2028-12-12 15:00:00 +0100
last_modified_at: 2027-07-01
permalink: /articles/four-percent-rule
excerpt: "Taking 4% a year, raised with inflation, lasted 30 years in almost every period of US history. Every plan that ran out of money started between 1964 and 1969, and high inflation did the damage."
description: "The 4% rule tested on US data from 1871 to 2025: it lasted 30 years in almost every start, failed only for retirements that began between 1964 and 1969, and failed more often abroad."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The best-known number in retirement planning rests on one country and, for its worst case, on one decade. Inflation did the damage, and a crash on its own didn't."
key_points:
  - "With half in US shares and half in bonds, taking 4% in the first year and raising it with inflation lasted 30 years in about 96 of every 100 starting months since 1871. Every failure started between 1964 and 1969."
  - "Rising prices broke those plans, because they raised the withdrawals and hurt the bonds at the same time. What happens in the first ten years of a retirement decides most of the outcome."
  - "Across 16 markets the rule held in only about two of every three starting years. In the United States, costs of 1% a year made about one plan in seven fail."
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

How much can be taken from a portfolio each year without running out? In the United States, taking 4% in the first year and raising that amount with inflation lasted 30 years in almost every period since 1871. The plans that failed all started between 1964 and 1969, and what broke them was a decade of rising prices. The number matters to anyone who pays an income out of invested money, because read the other way it says how much capital that income needs. I use Robert Shiller's monthly US data from January 1871 to December 2025 and the yearly returns of 16 markets from 1871 to 2020, where that database ends. The test shows what these plans would have paid in the past, before taxes and, except where I say so, before costs. It can't give the odds for the next 30 years.

## Every Failure Started Between 1964 and 1969

The rule comes from William Bengen, a financial planner, in [Determining Withdrawal Rates Using Historical Data](https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf){:target="_blank"} (Journal of Financial Planning, 1994). He went through US returns from 1926 with half in shares and half in intermediate-term government bonds. A first withdrawal of 4%, followed by the same amount plus inflation, "should be safe", he wrote, because "in no past case has it caused a portfolio to be exhausted before 33 years". The 4% applies to the starting value only. After that the portfolio can double or halve and the withdrawal just follows prices.

The same test can be run on 55 more years of history, and for every month instead of every year. For each starting month I looked for the highest first withdrawal that could have been kept up, raised with inflation, for 30 years. In some decades that was far above 4%, and in one it was below:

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

**A 4% plan lasted 30 years in about 96 of every 100 starting months, and every one that failed started between 1964 and 1969.** The worst start was May 1965, when 3.6% was the most the portfolio could bear. Half of all starting months could have paid 6% or more. So the rule is set by the worst few years of the record and says little about a typical retirement.

The best-known follow-up, the Trinity study of Philip Cooley, Carl Hubbard and Daniel Walz, [Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable](https://www.aaii.com/files/pdf/6794_retirement-savings-choosing-a-withdrawal-rate-that-is-sustainable.pdf){:target="_blank"} (AAII Journal, 1998), found about the same from 1926 on. The older years, from 1871 to 1925, which neither study had, contain no failure at all.

## Inflation Did More Damage Than the Crash

Why did 1965 fail and 1929 survive? The shares don't explain it. Ten years after the start they had lost between an eighth and a sixth of their value after inflation, in both plans. The explanation lies in the other half of the portfolio and in the size of the withdrawals:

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

**Fifteen years in, the 1965 retiree was taking out about two and a half times as many dollars as at the start, while the 1929 retiree was taking out about the same.** Prices fell in the early 1930s, so in the years after the crash the withdrawals shrank just when the shares were down, and falling interest rates lifted the bonds. After 1965 inflation rose for more than a decade, interest rates rose with it and the bonds lost money after inflation. Both halves of the portfolio shrank while the bill grew. Bengen saw this as well: it is "not a deflationary period like the Depression that is to be truly feared".

The order of the returns matters as much as their average. Over 30 years the 1965 and 1929 portfolios earned about the same each year after inflation. Had the 1965 returns come in reverse order, with the good 1980s and 1990s first, the same portfolio could have paid about twice as much. Across all starting months, the returns of the first ten years decided most of the difference between a good and a bad start, and those of the last twenty almost none of it. A portfolio drained early has little left to grow when the good years come. [US shares rarely lost money over twenty years](/articles/time-diversification), but that is for someone who leaves the money alone. A retiree takes some out every year, also when prices are low.

The plan that started in January 2000, close to the peak of the dot-com boom, is the hard test since Bengen's article. Its shares did worse in the first ten years than in the other two plans, but inflation was low and the bonds did well. After 25 withdrawals it still had about 70% of the starting amount left after inflation.

## Half in Shares Was Enough

The bonds that failed in 1965 raise the question of whether a retiree should hold them at all. The answer from the long record is yes, but the mix matters less than the size of the first withdrawal:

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

**With anywhere between half and three quarters in shares, 4% lasted in almost every starting month.** Bengen advised that same range, and the longer record agrees. With only a quarter in shares the plan failed far more often, about one start in six. With nothing but shares 4% lasted about as often as with half, but the worst start becomes September 1929, when the highest rate that lasted was only about 3%. So holding bonds next to shares did help in the worst case, even with the bond losses after 1965.

The first withdrawal matters far more than the mix. With half in shares, a first withdrawal of 5% lasted in only about seven of every ten starting months, and 6% in half of them. One percentage point looks small on paper, but at 4% it is a quarter more spending, every year, from the same money.

## 4% Failed at Some Point in Every Market

All of this is one country, and one with an unusually good century behind it. Wade Pfau made that point in [An International Perspective on Safe Withdrawal Rates](https://www.financialplanningassociation.org/sites/default/files/2021-10/DEC10%20JFP%20Pfau%20PDF.pdf){:target="_blank"} (Journal of Financial Planning, 2010). With an even split between shares and bonds, 4% failed at some point in all 17 countries he studied. The same check on other data, for 16 markets with their own shares, bonds and inflation, shows how lucky the American record was:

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

**Across the 16 markets a 4% plan lasted in only about two of every three starting years, and in none of them did it last every time.** Denmark, Japan and the United States came closest. France did worst: a plan started in 1943, in the middle of the German occupation, could pay almost nothing, because in the ten years after it both French shares and bonds lost nearly all their value after inflation.

The world wars explain part of the gap, but not all of it. Spain and Portugal had their worst start in 1974 and Australia in 1970, in the same decade of high inflation that hurt the American plans. A US investor who reads the American record as the odds for the next 30 years assumes the future will look like that record, and the other 15 markets show how much rests on that.

## One Episode and No Costs

The US record looks more solid than it is. The starting months overlap, so 155 years of data hold only five separate periods of 30 years, and all the failures come from the same burst of inflation. Leave out the starts from 1964 to 1969 and no 4% plan fails. **The difference between a rule that always worked and one that sometimes failed is a single episode.**

The plan also pays no costs. A yearly cost of 1% of the portfolio, for funds and advice together, made about one 4% plan in seven run out of money. A retirement of 40 years instead of 30 had about the same effect.

The last assumption is the bond. I use a ten-year bond, and Bengen used shorter ones, which lose less when interest rates rise. With a two-year bond 4% never failed at all. That probably explains most of the gap between the shortest time Bengen found for a 4% plan to run out of money, 33 years, and mine of 24. It also shows how thin the margin is: the same rule passes or fails on the maturity of the bonds, which is the number of years until they are paid back.

## What This Means for a Retirement Income Plan

The 4% rule describes the worst American case before costs, rounded up a little. As a starting point for how much capital an income needs, it holds up reasonably well. As a promise it doesn't, since either costs of 1% or a history like that of most other countries is enough to break it. A plan with those costs that also has to survive the 1960s needs about 31 times the yearly income instead of 25.

In most periods the rule was also too careful. The typical 4% plan ended its 30 years with as much money as it started with, after inflation. One simple change would have made it safe in every starting month: skip the inflation raise after a year in which the portfolio lost money. The price is a lower income, because in the typical plan the last withdrawal was worth about a quarter less than it would have been with all the raises.

The price of shares at the start gives some warning. Shiller's cyclically adjusted P/E (CAPE) compares share prices with ten years of average earnings, and every failure started when shares were in their most expensive fifth on this measure. The signal isn't precise, though. Starts in the early 1990s were just as expensive and still did well, in line with [what CAPE says about the next ten years](/articles/cape-ratio-predictive-power).

For anyone who follows such a plan, the first ten years are the ones to watch, and inflation deserves as much attention as share prices. The number to follow is the withdrawal as a share of what is left in the portfolio. In the May 1965 plan it doubled in ten years, with 20 years still to go, and the cause was visible in the price index long before the money ran out.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price of the S&P Composite index, the long interest rate, consumer prices and CAPE. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds after inflation for 16 countries, 1871 to 2020 (its last year), used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes, with dividends reinvested. The long interest rate is the yield on ten-year US government bonds, with older long-term government yields before 1953.

**What I did to it:** the bond return is that of a ten-year bond bought at par at the yield of the month and sold a month later at the new yield. All returns are after consumer prices, so a constant real withdrawal is a fixed amount. Each plan has 30 withdrawals at the start of the year and goes back to its mix once a year. The highest rate is one divided by the sum of the inverse growth factors up to each withdrawal. A plan lasts when all 30 withdrawals are paid in full. The other maturities use the ten-year yield. For the 16 markets the starts are calendar years, and only periods without a missing year count.

**Limits:** no taxes, and no trading costs except where stated. Monthly averages smooth the share prices a little. The bond is a calculation from yields, and its yield before 1953 comes from other sources than after. Years with closed markets are missing from the 16 countries, so their worst cases are probably too mild. The plan starting in January 2000 covers 25 of its 30 years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** William Bengen, [Determining Withdrawal Rates Using Historical Data](https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf){:target="_blank"} (Journal of Financial Planning, 1994, reprinted in 2004). Philip Cooley, Carl Hubbard and Daniel Walz, [Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable](https://www.aaii.com/files/pdf/6794_retirement-savings-choosing-a-withdrawal-rate-that-is-sustainable.pdf){:target="_blank"} (AAII Journal, 1998). Wade Pfau, [An International Perspective on Safe Withdrawal Rates: The Demise of the 4 Percent Rule?](https://www.financialplanningassociation.org/sites/default/files/2021-10/DEC10%20JFP%20Pfau%20PDF.pdf){:target="_blank"} (Journal of Financial Planning, 2010).

{% include ft-charts-script.html %}
