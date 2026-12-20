---
title: "Sequence-of-Returns Risk: Same Return, Different Retirement"
seo_title: "Sequence of Returns Risk Tested on US Data Since 1871"
date: 2028-10-05 15:00:00 +0200
last_modified_at: 2028-10-05
permalink: /articles/sequence-of-returns-risk
excerpt: "Two US retirements that began in 1923 and 1969 earned the same 5.5% a year after inflation. Taking 4% a year, one ended with almost three times its starting value and the other ran out of money. Since 1871, every 4% plan that ran out did so because of the order of its returns."
description: "Sequence of returns risk tested on US data from 1871 to 2025 and 16 markets: with the same average return, the order of the years decided whether a 4% withdrawal plan lasted."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "For an investor who leaves the money alone, the order of good and bad years makes no difference. For one who takes money out every year, it can decide whether the money lasts."
key_points:
  - "In US data since 1871, a plan taking 4% a year from half shares and half bonds never ran out of money when each 30-year period's return was spread evenly over its years. In the real order of the years, 56 of 1,500 plans ran out."
  - "The years around retirement weigh most: in a simple calculation, one year as bad as 1917 cut the income of a whole retirement by about a quarter when it came just before or after the last pay cheque, and by about 2% when it came in the first year of saving."
  - "In 16 markets the order of the years made about one plan in eight run out that the average return alone would have carried, and saved about one in twenty."
cover:
  image: /assets/images/articles/sequence-of-returns-risk/cover.jpg
  alt: "A dark romantic painting of an old man in a small golden boat on a calm sea at dusk, with an angel beside him pointing up at a break of light in heavy storm clouds."
  credit: "The Voyage of Life: Old Age, Thomas Cole, 1842, public domain (National Gallery of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Thomas_Cole_-_The_Voyage_of_Life_Old_Age,_1842_(National_Gallery_of_Art).jpg"
  position: "60% 70%"
  creator: "Thomas Cole"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Two Americans retire with half their savings in US shares and half in government bonds, one in August 1923 and the other in January 1969. Over the next 30 years both portfolios earn almost exactly the same, about 5.5% a year after inflation. Both take out 4% of the starting value in the first year and the same amount, raised with prices, every year after. The first retiree ends with almost three times the money they started with. The second runs out of money in the last year.

Does the order of the returns matter as much as their average? For an investor who adds and takes nothing, it doesn't matter at all. For a retiree it decided almost everything in the US record: since 1871, no 4% plan would have run out of money if each period's return had come evenly, year after year, and every plan that did run out failed on the order of its years. This is what planners call sequence-of-returns risk, and it applies to any portfolio that pays out a fixed amount, from a retirement account to an endowment. I use Robert Shiller's monthly US data from 1871 to 2025 and the yearly returns of 16 markets from 1871 to 2020. The test is about the order of returns for someone who withdraws. It does not question that shares earned more than bonds over long periods, or that holding both lowers risk.

## Without Withdrawals the Order Makes No Difference

The arithmetic is simple. A portfolio that gains 30% and then loses 20% ends at the same place as one that loses 20% first and then gains 30%, because the returns multiply. Take money out between the two years and the order starts to matter: money taken out after a loss is a larger share of what is left, and that share is gone before the recovery comes. William Bengen, the planner behind the 4% rule, saw it in his clients' worst cases in 1994, with "stocks having performed so dismally so early in retirement".[^bengen]

The two retirements of 1923 and 1969 earned the same return in a different order:

{% capture code_pair %}
```python
# pip install financetoolkit
import numpy as np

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


def path(start, weight=0.5, years=30):
    """Real yearly growth of half shares and half bonds, rebalanced once a year."""
    i = shiller.index.get_loc(start)
    return np.array([
        weight * shares[i + 12 * k + 12] / shares[i + 12 * k] + (1 - weight) * bonds[i + 12 * k + 12] / bonds[i + 12 * k]
        for k in range(years)
    ])


def balance(growth, rate=0.04):
    """Balance of $100 just before each withdrawal of $4 plus inflation, at the start of each year."""
    left, out = 100.0, [100.0]
    for g in growth:
        left = max(left - 100 * rate, 0) * g
        out.append(left)
    return out


for start in ("1923-08", "1969-01"):
    growth = path(start)
    return_per_year = growth.prod() ** (1 / 30) - 1
    taking_4 = balance(growth)
    taking_nothing = balance(growth, rate=0)
    print(start, round(return_per_year, 4), round(taking_4[-1], 1), round(taking_nothing[-1], 1))
```
{% endcapture %}
{% include ft-chart.html id="sor-pair" src="/assets/data/article-charts.json" label="Balance of two US retirement plans that started in August 1923 and January 1969, with and without a yearly withdrawal of 4 percent" code=code_pair mcp="Using Robert Shiller's US stock market data, what were the real total return price of the S&P Composite, the long interest rate and the consumer price index in August of every year from 1923 to 1953, and in January of every year from 1969 to 1999?" %}

**Without withdrawals both plans ended at about five times their starting value. With $4 a year taken out, one ended with $271 and the other ran out.** The 1923 retiree had a cheap market and a strong start: the money doubled in the first six years, so even the crash of 1929 and the Depression after it took a slice off a large balance. The 1969 retiree started in an expensive market and met the oil shock of 1973 and a decade of inflation, which hurt shares and bonds at once. After ten years less than half of the money was left. The good years of the 1980s and 1990s came, but they worked on too small a balance to make up for it.

## Only the Order of Returns Broke 4% Plans

The test can be run on every starting month from 1871 to 1995, 1,500 plans that each ran their full 30 years by 2025. For each one I compare two versions: the real path, and a smooth path that earns the plan's own 30-year return evenly every year. Without withdrawals the two end at exactly the same value, so any gap between them is the order of the years and nothing else.

Up to about 5% a year, the higher the withdrawal, the wider the gap between the real order and the smooth path:

{% capture code_rates %}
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


def growth(weight=0.5, years=30):
    """Real yearly growth of the mix: a row per starting month, a column per year."""
    i = np.arange(len(shares) - 12 * years)
    return np.column_stack([
        weight * shares[i + 12 * k + 12] / shares[i + 12 * k] + (1 - weight) * bonds[i + 12 * k + 12] / bonds[i + 12 * k]
        for k in range(years)
    ])


def ran_out(paths, rate):
    """Whether each plan failed to pay one of its 30 withdrawals in full."""
    left, failed = np.ones(len(paths)), np.zeros(len(paths), dtype=bool)
    for k in range(paths.shape[1]):
        failed |= left < rate - 1e-12
        left = np.maximum(left - rate, 0) * paths[:, k]
    return failed


def smooth(paths):
    """Each plan's own 30-year return, earned evenly every year."""
    even = np.exp(np.log(paths).mean(axis=1))
    return np.repeat(even[:, None], paths.shape[1], axis=1)


paths = growth()
rates = [0.03, 0.035, 0.04, 0.045, 0.05, 0.055, 0.06, 0.065]
by_rate = pd.DataFrame({
    "Returns in their real order": [ran_out(paths, r).mean() for r in rates],
    "Same return every year": [ran_out(smooth(paths), r).mean() for r in rates],
}, index=rates)

# where it misleads: valuation at the start, a yearly cost and other mixes
starts = shiller.index[: len(paths)]
cape = shiller["CAPE"].reindex(starts)
by_cape = pd.Series(ran_out(paths, 0.04), index=starts).groupby(pd.qcut(cape, 5)).mean()
after_costs = ran_out(paths * 0.99, 0.04).mean(), ran_out(smooth(paths * 0.99), 0.04).mean()
all_shares = ran_out(growth(1.0), 0.04).mean()
```
{% endcapture %}
{% include ft-chart.html id="sor-rates" src="/assets/data/article-charts.json" label="Share of 30-year US withdrawal plans that ran out of money, real order of returns against the same return every year, by withdrawal rate" code=code_rates mcp="Using Robert Shiller's US stock market data from 1871 to 2025, what were the real total return price of the S&P Composite and the long interest rate every December, and what compounded return per year after inflation did US shares earn over each 30-year period from one December to the December 30 years later?" %}

**At 4% a year the smooth path never ran out of money, and 56 plans in the real order did.** All of them started between 1964 and 1969, the retirements that met the inflation of the 1970s early on. So in US history the [4% rule](/articles/four-percent-rule) never failed because the average return was too low, only because the bad years came first. At 5% the gap is wider still: about three plans in ten ran out in the real order, against about one in ten on the smooth path.

The order cuts both ways. Close to half of all plans ended with less than their smooth path and the rest with more. At the highest rates the real order even rescued more plans than it broke, because a good start can carry a withdrawal that the average alone could not.

## The 1960s Were Unlucky in Their Order

How unusual was the order of the US record? One way to see it is to keep each plan's own 30 years and shuffle them, a thousand times over, so that the return stays the same and only the order changes. The plans that started in the 1960s stand out:

{% capture code_decades %}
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

i = np.arange(len(shares) - 360)
paths = np.column_stack([
    0.5 * shares[i + 12 * k + 12] / shares[i + 12 * k] + 0.5 * bonds[i + 12 * k + 12] / bonds[i + 12 * k]
    for k in range(30)
])


def ran_out(paths, rate=0.04):
    """Whether each plan failed to pay one of its 30 withdrawals in full."""
    left, failed = np.ones(len(paths)), np.zeros(len(paths), dtype=bool)
    for k in range(paths.shape[1]):
        failed |= left < rate - 1e-12
        left = np.maximum(left - rate, 0) * paths[:, k]
    return failed


# keep each plan's own 30 years and put them in a random order, 1,000 times
rng = np.random.default_rng(1)
shuffled = np.zeros(len(paths))
for _ in range(1000):
    order = rng.permuted(np.tile(np.arange(30), (len(paths), 1)), axis=1)
    shuffled += ran_out(np.take_along_axis(paths, order, axis=1))
shuffled /= 1000

starts = shiller.index[: len(paths)]
by_decade = pd.DataFrame({"Real order": ran_out(paths), "Same years, shuffled": shuffled}, index=starts)
by_decade = by_decade.groupby(starts.str[:3] + "0s").mean()
```
{% endcapture %}
{% include ft-chart.html id="sor-decades" src="/assets/data/article-charts.json" label="Share of US withdrawal plans at 4 percent a year that ran out of money, real order against shuffled order of the same years, by decade of the start" code=code_decades mcp="Using Robert Shiller's US stock market data, what were the real total return price of the S&P Composite, the long interest rate and the consumer price index every January from 1950 to 2000?" %}

**Almost half of the 4% plans that started in the 1960s ran out of money. With the same years in a random order, about one in twenty would have.** The 1950s show the reverse. Those retirements earned the lowest returns of any decade, about 3% a year after inflation, yet none ran out, because the strong markets of the 1950s and early 1960s came first and built a cushion before the bad years arrived. Shuffled, about one in eight of them would have failed.

Over the whole record the real order was no worse than chance: about 4% of plans ran out either way. So US history was not unusually unkind to retirees as a whole. The damage was concentrated in a few starting years, and which ones only became clear afterwards.

## The Years Around Retirement Weigh Most

A bad year does the most harm when the balance is largest, and for most savers that is the day they stop working. A simple calculation shows how much. Take a saver who puts the same amount away for 30 years and then lives on the savings for 30 more, with every year earning the long-run US return of half shares and half bonds, about 5% after inflation. Then replace one year with a loss as large as that of 1917, when the United States entered the First World War and prices rose by about a fifth, and move that year through the 60:

{% capture code_zone %}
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

# calendar-year real returns of half shares and half bonds, 1871 to 2025
january = [i for i, month in enumerate(shiller.index) if month.endswith("-01")]
yearly = pd.Series(
    [0.5 * shares[b] / shares[a] + 0.5 * bonds[b] / bonds[a] - 1 for a, b in zip(january[:-1], january[1:])],
    index=[shiller.index[a][:4] for a in january[:-1]],
)
typical = np.exp(np.log1p(yearly).mean())
worst = 1 + yearly.min()


def income(growth):
    """Equal yearly income for 30 years from 30 equal yearly savings, all at the start of the year."""
    saved = sum(np.prod(growth[k:30]) for k in range(30))
    return saved / np.sum(1 / np.cumprod(np.r_[1, growth[30:59]]))


base = income(np.full(60, typical))
cut = []
for year in range(60):
    growth = np.full(60, typical)
    growth[year] = worst
    cut.append(income(growth) / base - 1)
```
{% endcapture %}
{% include ft-chart.html id="sor-zone" src="/assets/data/article-charts.json" label="Cut in yearly retirement income from one bad year, by the year of saving or retirement in which it comes" code=code_zone mcp="Using Robert Shiller's US stock market data from 1871 to 2025, what were the real total return price of the S&P Composite and the long interest rate every December, and in which calendar years did US shares lose the most after inflation?" %}

**The same bad year cut the income of a whole retirement by about a quarter when it came in the last year before retiring, and by about 2% when it came in the first year of saving.** Early in a career there is little money to lose, and late in retirement most of the money has been spent. The risk is largest in the decade or so on either side of the last pay cheque. Wade Pfau and Michael Kitces found much the same in their study of glide paths: the retirements that fail are the ones with a long stretch of poor returns in the first half.[^pk]

This part is a calculation, not history, and real bad years rarely come alone. But it shows why the same market fall means something very different to a 30-year-old and to someone who has just retired.

## The Order Hurt in 13 of 16 Markets

The US record is one country, and a lucky one. The Jordà-Schularick-Taylor Macrohistory Database has yearly returns on shares and government bonds for 16 rich countries, which allows the same comparison of the real order against the smooth path for every starting year:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly returns after inflation, 16 countries, 1871 to 2020
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None).astype(float)
bonds = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True, rounding=None).astype(float)
equity.index = bonds.index = [int(str(year)[:4]) for year in equity.index]


def ran_out(paths, rate=0.04):
    """Whether each plan failed to pay one of its 30 withdrawals in full."""
    left, failed = np.ones(len(paths)), np.zeros(len(paths), dtype=bool)
    for k in range(paths.shape[1]):
        failed |= left < rate - 1e-12
        left = np.maximum(left - rate, 0) * paths[:, k]
    return failed


rows = {}
for country in equity.columns:
    mixed = 1 + (equity[country] + bonds[country]) / 2
    windows = np.array([mixed.reindex(range(y, y + 30)).to_numpy() for y in mixed.index if y + 29 <= 2020])
    windows = windows[~np.isnan(windows).any(axis=1)]
    even = np.repeat(np.exp(np.log(windows).mean(axis=1))[:, None], 30, axis=1)
    rows[country] = {"Real order": ran_out(windows).mean(), "Same return every year": ran_out(even).mean()}

markets = pd.DataFrame(rows).T.sort_values("Real order", ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="sor-markets" src="/assets/data/article-charts.json" label="Share of withdrawal plans at 4 percent a year that ran out of money in 16 markets, real order of returns against the same return every year" code=code_markets mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly real returns on equity and on government bonds in each of the sixteen countries from 1871 to 2020?" %}

**Across the 16 markets the order of the years made about one plan in eight run out that its average return would have carried, and saved about one in twenty.** In 13 of the 16 the real order did worse than the smooth path. The Netherlands, Norway and Belgium show the largest gaps, mostly in plans that started just before or during the First World War, or in the 1960s, ahead of the inflation of the 1970s.

Where the average return itself was too low, the order hardly mattered. In France, Italy and Portugal, where shares and bonds lost much of their value in wars and inflation, about half or more of the plans ran out on either path. The order only decides the outcome when the average return is close to what the withdrawals need.

## Bad Orders Were Partly Visible at the Start

The shuffle treats every year as independent of the others, and real markets were not like that. Bad decades tended to follow expensive starts. Shiller's cyclically adjusted price-to-earnings ratio (CAPE) compares share prices with ten years of average earnings, and every US plan that ran out started when it was in its most expensive fifth. The typical plan from the cheapest fifth of months ended about half its starting value above its smooth path, and the typical plan from the most expensive fifth about half below it. The 1923 plan began at a CAPE of about 7, the 1969 plan at about 21. **Part of what looks like bad luck in the order was a high price at the start**, in line with [what CAPE says about the next ten years](/articles/cape-ratio-predictive-power).

The evidence is also thinner than 1,500 plans suggest. They overlap almost completely, so the US record holds only five separate 30-year retirements, and the 56 failures are one episode seen from 56 starting months.

Costs make the order matter more. With 1% a year taken off for funds and advice, about one plan in seven ran out in the real order, against about one in 50 on the smooth path. Holding only shares instead of half bonds gives the same picture as the main test: some plans ran out in the real order, and none on the smooth path.

## What This Means for a Retirement Income Plan

For a portfolio that only grows, the average return decides where it ends. For one that pays out a fixed amount, the order of the years can decide as much. In 155 years of US data a 4% plan never failed on its average return, and every plan that ran out did so because the bad years came first. Across 16 markets the order turned about one plan in eight from enough into not enough.

That puts the weight of a retirement plan on a short stretch: the ten years on either side of the last pay cheque, when the balance is largest and the withdrawals have just begun. A plan that is fine on its expected return can still fail there. The measures that reduce the risk all work on that stretch: a lower first withdrawal, spending that can be cut after a loss, a cash or bond buffer that pays the first years, or less in shares at the start of retirement and more later on, as Pfau and Kitces suggest. A valuation that is far above its history at the start is a warning worth taking seriously, since every US failure began there. Shares still earned far more than bonds over the long run in these data. What changes for a retiree is that the path counts as much as the return.

[^bengen]: [William P. Bengen, Determining Withdrawal Rates Using Historical Data, Journal of Financial Planning, 1994, reprinted 2004](https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf){:target="_blank"}
[^pk]: [Wade D. Pfau and Michael E. Kitces, Reducing Retirement Risk with a Rising Equity Glide-Path, working paper 2013, Journal of Financial Planning, January 2014](https://doi.org/10.2139/ssrn.2324930){:target="_blank"}

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price of the S&P Composite index, the long interest rate, consumer prices and CAPE. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds after inflation for 16 countries, 1871 to 2020 (its last year), used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes, with dividends reinvested. The long interest rate is the yield on ten-year US government bonds, with older long-term government yields before 1953.

**What I did to it:** the bond return is that of a ten-year bond bought at par at the yield of the month and sold a month later at the new yield. All returns are after consumer prices. Each plan holds half shares and half bonds, goes back to that mix once a year and takes 30 equal withdrawals after inflation at the start of each year. It runs out when one withdrawal can't be paid in full. The smooth path earns the plan's own compounded 30-year return every year. The shuffled order puts a plan's 30 yearly returns in a random order, 1,000 times per starting month, with a fixed random seed. The calculation of one bad year uses the compounded calendar-year return of the mix from 1871 to 2025, about 5.1%, and its worst calendar year, 1917, a loss of about 24%. For the 16 markets the starts are calendar years, and only periods without a missing year count. The CAPE groups are five groups of starting months of the same size.

**Limits:** no taxes, and no trading costs except where stated. Monthly averages smooth the share prices a little. The bond is a calculation from yields, and its yield before 1953 comes from other sources than after. The overlapping US plans hold only five separate 30-year periods. The shuffle treats years as independent, which real returns were not. Years with closed markets are missing from the 16 countries, so their worst cases are probably too mild.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** William Bengen, [Determining Withdrawal Rates Using Historical Data](https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf){:target="_blank"} (Journal of Financial Planning, 1994, reprinted in 2004). Wade Pfau and Michael Kitces, [Reducing Retirement Risk with a Rising Equity Glide-Path](https://doi.org/10.2139/ssrn.2324930){:target="_blank"} (Journal of Financial Planning, 2014). The [4% rule tested on US data from 1871 to 2025](/articles/four-percent-rule), on how much a retiree could take out each year.

{% include ft-charts-script.html %}
