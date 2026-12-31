---
title: "Target-Date Glide Paths Tested: Fewer Bad Outcomes, at a Cost"
seo_title: "Target-Date Fund Glide Paths Tested on US Data Since 1871"
date: 2037-12-22 15:00:00 +0100
last_modified_at: 2037-12-22
permalink: /articles/target-date-glide-path
excerpt: "Against a steady mix that left the typical US saver with the same pot, a target-date glide path cut the share of savers who retired with less than $100,000 from one in eight to one in twelve, and made the best outcomes smaller."
description: "Target-date glide paths tested on US data from 1871 to 2025 and 16 markets: moving from shares to bonds before retirement narrowed the range of outcomes, and failed when bonds fell too."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Target-date funds hold mostly shares for young savers and move into bonds as retirement comes closer. I tested what that did to the savings on retirement day, over 155 years of US data and in 16 markets."
key_points:
  - "Compared with a steady mix of shares and bonds that left the typical US saver with the same pot, the glide path cut the share of savers who retired with less than $100,000 from about one in eight to one in twelve, for $40,000 saved."
  - "It did so by softening the falls of the last ten years before retirement: about 23% for the typical saver, against 28% with the steady mix."
  - "It gave no protection when bonds lost along with shares: savers who retired around 1920 and in 2022 saw the same fall with both mixes, and in Germany the hyperinflation of 1923 made it the worse choice."
cover:
  image: /assets/images/articles/target-date-glide-path/cover.jpg
  alt: "Sepia photograph from 1893 of Otto Lilienthal in his glider, wings spread like a bat's, coming down over a hillside with a hazy plain and trees far below."
  credit: "Otto Lilienthal gliding in the Rhinow hills, Alex Krajewski, 1893, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Alex_Krajewsky_Otto_Lilienthal_Gleitflug_1893.jpg"
  position: "70% 50%"
  creator: "Alex Krajewski"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A saver who put $1,000 a year, raised with prices, into US shares and government bonds from the end of 1968 retired forty years later, at the end of 2008, a few months after the collapse of Lehman Brothers. With a target-date glide path, which moves the money from shares into bonds as retirement comes closer, the savings were worth about a fifth more than with a steady 72% in shares, a mix that did just as well in the typical case.

Does moving out of shares before retirement protect savers? The textbook starting point stays the same: shares carry more risk than bonds and have earned more over long periods, and the glide path puts that risk where the saver has the most working years left. In 155 years of US data it did what it promises, at the price of a smaller best case. Compared with a steady mix that left the typical saver with the same pot, it cut the share of savers who retired with less than $100,000 from about one in eight to one in twelve. That matters because target-date funds are a common default investment in US workplace pension plans, so many savers hold this schedule without ever choosing it. I use Robert Shiller's monthly US data from 1871 to 2025 and the yearly returns of 16 markets from 1871 to 2020. The test covers the savings on the day of retirement, not the years after it, and not the value of a worker's future pay.

## A Glide Path Holds Fewer Shares When the Pot Is Largest

The case for a glide path comes from economics. Zvi Bodie, Robert Merton and William Samuelson showed in 1992 that a young worker can take more investment risk, because there are many years of work left to make up for a loss, for example by working longer.[^bms] As those years run out, the portfolio should carry less risk. Target-date funds turned this into a fixed schedule. The one I test here is typical of them: it holds 90% in shares until about age 40 and then lowers that share step by step to 50% at 65.

To test it, a saver puts away $1,000 a year after inflation for 40 years, starting in every month from 1871 to 1985, which gives 1,380 savers who retire between 1911 and 2025. Each one gets a twin with a steady share in shares. That share is 72%, chosen because it leaves the median saver with the same pot as the glide path, so the two only differ in how the outcomes are spread. Next to them stands the glide path turned around, which starts in bonds and ends in shares:

{% capture code_paths %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]

# real value of US shares, and of a ten-year bond bought at par and rolled every month
shares = shiller["Real Total Return Price"].to_numpy()
before, now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + now / 12) ** -119
bond = (before / now) * (1 - discount) + discount + before / 12 - 1
bonds = ((1 + bond.fillna(0)).cumprod() / shiller["Consumer Price Index"]).to_numpy()

# yearly growth of shares and bonds for every 40-year saver, one row per starting month
starts = np.arange(len(shares) - 480)
stock_growth = np.column_stack([shares[starts + 12 * k + 12] / shares[starts + 12 * k] for k in range(40)])
bond_growth = np.column_stack([bonds[starts + 12 * k + 12] / bonds[starts + 12 * k] for k in range(40)])

# 90% in shares for 15 years, then down in equal steps to 50% in year 40
year = np.arange(40)
glide_path = np.where(year < 15, 0.9, 0.9 - (year - 14) * 0.4 / 25)
reversed_path = glide_path[::-1]


def pots(weights):
    """Real savings at retirement from $1,000 a year, rebalanced every year."""
    pot = np.zeros(len(starts))
    for k in range(40):
        pot = (pot + 1000) * (weights[k] * stock_growth[:, k] + (1 - weights[k]) * bond_growth[:, k])
    return pot


# the steady share in shares with the same median pot as the glide path
grid = np.arange(0.2, 1.0001, 0.005)
gap = [abs(np.median(pots(np.full(40, w))) - np.median(pots(glide_path))) for w in grid]
steady_share = grid[np.argmin(gap)]
```
{% endcapture %}
{% include ft-chart.html id="tdg-paths" src="/assets/data/article-charts.json" label="Share in shares over 40 years of saving for a glide path, a steady mix of 72 percent and the reversed glide path" code=code_paths mcp="Using Robert Shiller's US stock market data from 1871 to 2025, what were the real total return price of the S&P Composite, the long interest rate and the consumer price index in January of every year?" %}

**Averaged over the 40 years the glide path holds 77% in shares, yet it matches a steady mix with only 72%.** The gap comes from the size of the pot. In the early years, when the glide path holds the most shares, there is little money saved, and by the last years, when it holds the fewest, most of the money has gone in and grown. Anup Basu and Michael Drew called this the portfolio size effect.[^bd] So a glide path takes its least risk with the most money, and that is what it was designed to do.

## The Same Typical Pot, a Narrower Range

Both mixes ended with a median pot of about $159,000 for the $40,000 they put in, and both had the same worst case: a retirement in the summer of 1920, after the inflation of the First World War had eaten into bonds as well as shares. In between, the glide path pulled both ends of the range towards the middle:

{% capture code_range %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]

# real value of US shares, and of a ten-year bond bought at par and rolled every month
shares = shiller["Real Total Return Price"].to_numpy()
before, now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + now / 12) ** -119
bond = (before / now) * (1 - discount) + discount + before / 12 - 1
bonds = ((1 + bond.fillna(0)).cumprod() / shiller["Consumer Price Index"]).to_numpy()

starts = np.arange(len(shares) - 480)
stock_growth = np.column_stack([shares[starts + 12 * k + 12] / shares[starts + 12 * k] for k in range(40)])
bond_growth = np.column_stack([bonds[starts + 12 * k + 12] / bonds[starts + 12 * k] for k in range(40)])

year = np.arange(40)
glide_path = np.where(year < 15, 0.9, 0.9 - (year - 14) * 0.4 / 25)


def pots(weights):
    """Real savings at retirement from $1,000 a year, rebalanced every year."""
    pot = np.zeros(len(starts))
    for k in range(40):
        pot = (pot + 1000) * (weights[k] * stock_growth[:, k] + (1 - weights[k]) * bond_growth[:, k])
    return pot


mixes = {
    "Glide path": glide_path,
    "Steady 72%": np.full(40, 0.72),
    "Steady 77%": np.full(40, glide_path.mean()),
    "Reversed": glide_path[::-1],
}
percentiles = pd.DataFrame({name: np.quantile(pots(w), [0.1, 0.25, 0.5, 0.75, 0.9]) for name, w in mixes.items()},
                           index=["10th percentile", "25th percentile", "Median", "75th percentile", "90th percentile"])

# share of savers who retired with less than $100,000
below_100k = {name: (pots(w) < 100_000).mean() for name, w in mixes.items()}
```
{% endcapture %}
{% include ft-chart.html id="tdg-range" src="/assets/data/article-charts.json" label="Real savings at retirement after 40 years of 1,000 dollars a year, glide path against steady mixes and the reversed path, by percentile" code=code_range mcp="Using Robert Shiller's US stock market data from 1871 to 2025, what were the real total return price of the S&P Composite and the long interest rate every December, and how much did US shares and ten-year bonds return after inflation in each calendar year?" %}

**For the same median, one in ten glide path savers ended with less than about $108,000, against $95,000 with the steady mix.** At the top it worked the other way round: one in ten ended with more than about $209,000, against $233,000. So the glide path gave up some of the best outcomes in return for better bad ones, much like an insurance premium. The gain was largest among the poor outcomes that were fairly common and faded towards the very worst, where the 1920 retirements left both mixes in the same place.

Basu and Drew drew the opposite conclusion from the portfolio size effect: because most of the growth comes in the last years, when a lifecycle fund has already moved into bonds, they argued that the fund works against the saver. Mixes that end with more in shares, such as the reversed path in the second tab, do leave the median saver with more money, about $170,000 for the reversed path. But their 10th percentile is also lower than the glide path's, because they hold the most shares when the pot is largest. Both sides are right about their own measure: the glide path gives up return in the typical case and buys a narrower range with it.

## Smaller Falls in the Last Ten Years

The promise of a glide path is about the years just before retirement, when a fall in shares hits the most money and there is little time left to make it back. One way to see whether it kept that promise is the largest fall in the savings in the last ten years before retirement. The deepest falls came for savers who retired in the years after the First World War and in the 1930s, after the crash of 1929:

{% capture code_falls %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]

# real value of US shares, and of a ten-year bond bought at par and rolled every month
shares = shiller["Real Total Return Price"].to_numpy()
before, now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + now / 12) ** -119
bond = (before / now) * (1 - discount) + discount + before / 12 - 1
bonds = ((1 + bond.fillna(0)).cumprod() / shiller["Consumer Price Index"]).to_numpy()

year = np.arange(40)
glide_path = np.where(year < 15, 0.9, 0.9 - (year - 14) * 0.4 / 25)


def monthly_pot(weights, start):
    """Real savings at every month end of the 40 years, $1,000 a year, rebalanced every year."""
    out, pot = [], 0.0
    for k in range(40):
        in_shares, in_bonds = weights[k] * (pot + 1000), (1 - weights[k]) * (pot + 1000)
        for m in range(12):
            i = start + 12 * k + m
            in_shares *= shares[i + 1] / shares[i]
            in_bonds *= bonds[i + 1] / bonds[i]
            out.append(in_shares + in_bonds)
        pot = in_shares + in_bonds
    return np.array(out)


def worst_fall(path):
    """Largest fall from the highest value within the last ten years."""
    last = path[-120:]
    return (last / np.maximum.accumulate(last) - 1).min()


retirement = pd.PeriodIndex(shiller.index[480:].astype(str), freq="M")
falls = pd.DataFrame({
    "Glide path": [worst_fall(monthly_pot(glide_path, s)) for s in range(len(shares) - 480)],
    "Steady 72%": [worst_fall(monthly_pot(np.full(40, 0.72), s)) for s in range(len(shares) - 480)],
}, index=retirement)
```
{% endcapture %}
{% include ft-chart.html id="tdg-falls" src="/assets/data/article-charts.json" label="Largest fall in the savings during the last ten years before retirement, glide path against a steady 72 percent in shares, by month of retirement" code=code_falls mcp="Using Robert Shiller's US stock market data from 1871 to 2025, what were the real total return price of the S&P Composite and the long interest rate every month, and what were the largest falls in US shares after inflation?" %}

**In nine of every ten retirements the glide path's largest fall in the last ten years was the smaller one.** For the typical saver it was a fall of about 23%, against 28% with the steady mix. For a saver who retired in the middle of 1932, near the bottom of the Depression, the steady mix had lost more than half of the savings in less than three years and the glide path about a third.

This is also where the glide path differs from simply holding fewer shares. A steady mix carries the same share of risk in year five as in year 39, while the glide path saves its caution for the years in which a loss is hardest to make back.

## It Fell Behind in Booms and When Bonds Fell Too

A smaller fall before retirement does not always mean a larger pot on the day itself. Retirement by retirement, the glide path ended with the larger pot only about half the time:

{% capture code_lead %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]

# real value of US shares, and of a ten-year bond bought at par and rolled every month
shares = shiller["Real Total Return Price"].to_numpy()
before, now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + now / 12) ** -119
bond = (before / now) * (1 - discount) + discount + before / 12 - 1
bonds = ((1 + bond.fillna(0)).cumprod() / shiller["Consumer Price Index"]).to_numpy()

starts = np.arange(len(shares) - 480)
stock_growth = np.column_stack([shares[starts + 12 * k + 12] / shares[starts + 12 * k] for k in range(40)])
bond_growth = np.column_stack([bonds[starts + 12 * k + 12] / bonds[starts + 12 * k] for k in range(40)])

year = np.arange(40)
glide_path = np.where(year < 15, 0.9, 0.9 - (year - 14) * 0.4 / 25)
straight_line = 0.9 - year * 0.6 / 39


def pots(weights, keep=slice(None)):
    """Real savings at retirement from $1,000 a year, rebalanced every year."""
    pot = np.zeros(len(starts))
    for k in range(40):
        pot = (pot + 1000) * (weights[k] * stock_growth[:, k] + (1 - weights[k]) * bond_growth[:, k])
    return pot[keep]


retirement = pd.PeriodIndex(shiller.index[480:].astype(str), freq="M")
lead = pd.Series(pots(glide_path) / pots(np.full(40, 0.72)) - 1, index=retirement)

# where it misleads: the two halves of the record, and a straight line from 90% to 30% against its own steady mix (49%)
early, late = retirement.year < 1969, retirement.year >= 1969
worst_tenth = {
    "retired 1911-1968": (np.quantile(pots(glide_path, early), 0.1), np.quantile(pots(np.full(40, 0.72), early), 0.1)),
    "retired 1969-2025": (np.quantile(pots(glide_path, late), 0.1), np.quantile(pots(np.full(40, 0.72), late), 0.1)),
    "straight line": (np.quantile(pots(straight_line), 0.1), np.quantile(pots(np.full(40, 0.49)), 0.1)),
}
```
{% endcapture %}
{% include ft-chart.html id="tdg-lead" src="/assets/data/article-charts.json" label="Savings at retirement with the glide path against a steady 72 percent in shares, percent difference by month of retirement" code=code_lead mcp="Using Robert Shiller's US stock market data from 1871 to 2025, what were the real total return price of the S&P Composite, the long interest rate and the consumer price index every December from 1929 to 2025?" %}

The glide path was furthest ahead for savers who retired at the end of 1974, after the oil embargo and a bear market had cut US shares by close to half: their savings were almost 30% larger. It was well ahead after the crash of 1929 to 1932 and after 2008 as well. It fell furthest behind for savers who retired after long rises in shares, in the boom of the 1950s, just before the crash of 1929 and at the peak of the dot-com bubble in 2000. Those savers had moved into bonds while shares kept climbing.

**The glide path protected against a fall in shares and gave no protection when bonds fell as well.** In 2022, when inflation rose to its highest in four decades, savers who retired at the end of the year lost about a quarter of their savings over the last ten years with either mix. Around 1920, after the inflation of the First World War, the falls were about two fifths with both. When both assets fall, moving from one to the other does not help.

## Most Other Markets Showed the Same Trade

The United States had an unusually good century for shares, so the same test needs other markets. The Jordà-Schularick-Taylor Macrohistory Database has yearly returns on shares and government bonds for 16 countries. Each gets its own steady mix with the same median pot as its glide path:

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

year = np.arange(40)
glide_path = np.where(year < 15, 0.9, 0.9 - (year - 14) * 0.4 / 25)


def pots(weights, stock_growth, bond_growth):
    """Real savings at retirement from $1,000 a year, rebalanced every year."""
    pot = np.zeros(len(stock_growth))
    for k in range(40):
        pot = (pot + 1000) * (weights[k] * stock_growth[:, k] + (1 - weights[k]) * bond_growth[:, k])
    return pot


rows = {}
for country in equity.columns:
    windows = [(equity[country].reindex(range(y, y + 40)).to_numpy(), bonds[country].reindex(range(y, y + 40)).to_numpy())
               for y in equity.index if y + 39 <= 2020]
    windows = [w for w in windows if not (np.isnan(w[0]).any() or np.isnan(w[1]).any())]
    stock_growth, bond_growth = 1 + np.array([w[0] for w in windows]), 1 + np.array([w[1] for w in windows])
    glide = pots(glide_path, stock_growth, bond_growth)
    grid = np.arange(0.2, 1.0001, 0.005)
    medians = np.array([np.median(pots(np.full(40, w), stock_growth, bond_growth)) for w in grid])
    best = np.argmin(np.abs(medians - np.median(glide)))
    steady = pots(np.full(40, grid[best]), stock_growth, bond_growth)
    rows[country] = {"steady share": grid[best], "median fit": medians[best] / np.median(glide),
                     "10th percentile": np.quantile(glide, 0.1) / np.quantile(steady, 0.1) - 1}

markets = pd.DataFrame(rows).T
markets = markets[(markets["median fit"] - 1).abs() <= 0.01].sort_values("10th percentile", ascending=False)
```
{% endcapture %}
{% include ft-chart.html id="tdg-markets" src="/assets/data/article-charts.json" label="10th percentile of savings at retirement, glide path against a steady mix with the same median, in 15 markets" code=code_markets mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what were the yearly real returns on equity and on government bonds in each of the sixteen countries from 1871 to 2020?" %}

**In 12 of 15 markets the glide path's 10th percentile was higher than the steady mix's, typically by about 6%.** Japan is left out because no steady mix came close to its glide path's median. The clearest exception is Germany, and it makes the same point as 2022. In the hyperinflation of 1923 German government bonds lost all of their value, so the savers who retired in the 1920s and had moved into bonds lost the most. Denmark and Norway ended slightly behind.

## A Few Retirement Years Carry the US Result

The US record looks large, with 1,380 savers, but savers who start a month apart share almost all of their 40 years. In 155 years there are only three separate 40-year periods, so the result rests on a handful of episodes, which shows when the record is split in two. For savers who retired before 1969 the glide path's 10th percentile was only about 3% higher than the steady mix's: the poorest outcomes there were the retirements around 1920, which it barely helped. For those who retired from 1969 it was about 19% higher. Their poorest outcomes were the retirements of the early 1980s, after a decade of inflation in which shares and bonds both lost money. There the glide path's lead came from its start rather than its end: it had held more shares in the strong markets of the 1940s and 1950s.

The exact schedule mattered less. A straight line from 90% to 30% in shares, tested against its own steady mix of 49%, gave a 10th percentile about 17% higher with almost the same 90th percentile.

Holding only shares is the comparison many readers will make next. In the US record it left a larger pot than the glide path in most histories, even at the 10th percentile, which says more about the strong US century than about risk. Its falls before retirement were far deeper, about 36% for the typical saver and more than three quarters in the worst case, and in five of the 16 markets its 10th percentile was lower than the glide path's. Shares stay the riskier asset. The glide path is a way of deciding when to carry that risk.

Retirement day is also not the end of the plan. A retiree who lives on the savings for 30 years holds about half in shares at 65 on this schedule, and [the order of returns in the first years of retirement](/articles/sequence-of-returns-risk) can matter as much as the pot itself. A glide path that protects the pot on the day says nothing about how long the money lasts after it.

## What This Means for a Default Pension Fund

In US data since 1871 and in most other markets, a glide path did what it promised on the day of retirement. For the same typical outcome it left fewer savers with a small pot and gave the luckiest ones less, and it did that by softening the falls in shares of the last ten years. My reading is that this suits a default fund well, because the people in it never chose their risk and the worst outcomes weigh more than the best ones.

It has its limits too. The glide path protects against a fall in shares. It does nothing against inflation that hits shares and bonds together, as around 1920, in 2022 and in the German hyperinflation. A default fund that only moves from shares to bonds leaves that risk with the saver. Whether inflation-linked bonds or shorter maturities on the bond side would have done better in those years is a test of its own. And the critics' point holds on its own measure. Compared with a fund that keeps more in shares at the end, a glide path costs money in the typical case, so it is fairer to judge it on the range of outcomes it gives than on its median.

[^bms]: [Zvi Bodie, Robert C. Merton and William F. Samuelson, Labor Supply Flexibility and Portfolio Choice in a Life Cycle Model, Journal of Economic Dynamics and Control 16, 1992](https://ideas.repec.org/a/eee/dyncon/v16y1992i3-4p427-449.html){:target="_blank"}
[^bd]: [Anup K. Basu and Michael E. Drew, Portfolio Size Effect in Retirement Accounts: What Does It Imply for Lifecycle Asset Allocation Funds?, Journal of Portfolio Management 35, 2009](https://doi.org/10.3905/JPM.2009.35.3.061){:target="_blank"}

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price of the S&P Composite index, the long interest rate and consumer prices. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly returns on equity and government bonds after inflation for 16 countries, 1871 to 2020 (its last year), used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes, with dividends reinvested. The long interest rate is the yield on ten-year US government bonds, with older long-term government yields before 1953.

**What I did to it:** the bond return is that of a ten-year bond bought at par at the yield of the month and sold a month later at the new yield. All returns are after consumer prices. Each saver puts in $1,000 after inflation at the start of each of 40 years and retires at the end of the 40th; there is one saver per starting month from January 1871 to December 1985. Both portfolios go back to their target mix at the start of every year. The glide path holds 90% in shares for 15 years and then lowers the share in 25 equal steps to 50%. The steady share of 72% was chosen after the fact, as the one whose median pot comes closest to the glide path's (within 0.1%); in each of the 16 markets the steady share was matched the same way, and Japan, where no mix came within 1%, is left out. The largest fall is measured on the month-end value of the savings in the last 120 months, new savings included.

**Limits:** no costs or taxes, which would lower both portfolios about equally. Monthly averages smooth the share prices a little, and the bond is a calculation from yields. The overlapping US savers hold only three separate 40-year periods. Years with closed markets are missing from the 16 countries, so their worst cases are probably too mild. The test leaves out the saver's future pay, which is the reason the theory gives for a glide path, and the years after retirement.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Robert Shiller, [The Life-Cycle Personal Accounts Proposal for Social Security: A Review](https://www.nber.org/papers/w11300){:target="_blank"} (NBER Working Paper 11300, 2005), which runs lifecycle portfolios through US data from 1871. Wade Pfau, [The Portfolio Size Effect and Lifecycle Asset Allocation Funds: A Different Perspective](https://ideas.repec.org/p/ngi/dpaper/10-11.html){:target="_blank"} (GRIPS Discussion Paper 10-11, 2010), which reruns Basu and Drew's test for 17 countries and finds the case for a glide path holds once a saver dislikes bad outcomes. [Do stocks get safer over longer horizons?](/articles/time-diversification), on the idea behind holding more shares when young.

{% include ft-charts-script.html %}
