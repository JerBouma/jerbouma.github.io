---
title: "Sortino and Calmar Ratios: What Counting Only Losses Changed"
seo_title: "Sortino Ratio vs Sharpe Ratio: Tested on US Returns Since 1927"
date: 2034-04-18 15:00:00 +0200
last_modified_at: 2034-04-18
permalink: /articles/sortino-ratio-vs-sharpe
excerpt: "From 1927 to 2025 the Sortino ratio ranked 40 US industries almost exactly as the Sharpe ratio did. It put momentum behind the market, but two months of 1932 made most of that gap, and the Calmar ratio flattered bonds until inflation was counted."
description: "Sortino ratio vs Sharpe ratio, and the Calmar ratio, tested on 40 US industries and the market, value and momentum since 1927, and on shares, bonds and gold."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The Sharpe ratio counts a month of large gains as risk, just like a month of large losses. Frank Sortino's ratio and Terry Young's Calmar ratio count only the losses, and a century of US returns shows how often that changes the verdict."
key_points:
  - "From 1927 to 2025 the Sortino ratio ranked 40 US industries almost exactly as the Sharpe ratio did: nine of the ten best were the same, and no industry moved more than six places."
  - "Momentum had the same Sharpe ratio as the US market, 0.45, and a lower Sortino ratio, 0.59 against 0.68, because of its crashes. Most of that gap came from two months in the summer of 1932."
  - "The Calmar ratio put ten-year Treasuries ahead of shares from 1972 to 2025 before inflation and far behind them after it. On all three ratios, about three of the ten best industries in a three-year stretch were among the ten best in the next, little more than chance."
cover:
  image: /assets/images/articles/sortino-ratio-vs-sharpe/cover.jpg
  alt: "Painting of six blind men in grey and brown cloaks walking in a line across a field, holding on to each other's sticks and shoulders, the two in front falling into a ditch, with a village church behind them."
  credit: "The Parable of the Blind Leading the Blind, Pieter Bruegel the Elder, 1568, Museo di Capodimonte, Naples, public domain (Web Gallery of Art, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_The_Parable_of_the_Blind_Leading_the_Blind_-_WGA3511.jpg"
  position: "50% 30%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The Sharpe ratio is the usual yardstick for a fund: the return above a safe rate divided by how much the returns swing. From 1927 to 2025 a portfolio that bought the US shares with the highest returns over the past year and sold those with the lowest, the momentum strategy, had a Sharpe ratio of 0.45, the same as the US stock market. Measured with Frank Sortino's ratio, which only counts the losing months, momentum came out about a seventh behind the market, at 0.59 against 0.68.

Does measuring only the risk that hurts change which investment looks best? For most investments it did not. The Sortino ratio ranked 40 US industries almost exactly as the Sharpe ratio did, and it kept the order of shares, bonds, gold and a 60/40 mix. It did set back strategies with lopsided returns such as momentum, and there two months carried most of the difference. The Calmar ratio, which divides the return by the deepest fall, put bonds ahead of shares until inflation was counted.

That matters because funds are often presented with a high Sortino ratio, and at the Sharpe ratios of shares that number comes out at about one and a half times the Sharpe ratio, lopsided returns or not. Losses are what investors fear, and a measure of risk should reflect that. The test here only asks whether these ratios rank investments differently from the Sharpe ratio. I use Kenneth French's US industry and factor returns from 1927 to 2025, his factors for other regions from 1991, and Robert Shiller's data and the World Bank's gold price from 1972. The test doesn't cover option-selling or hedge fund strategies, whose returns can be far more lopsided than those of shares.

## Sortino and Young Counted Only the Losses

Harry Markowitz made the variance of returns the measure of risk in 1952.[^markowitz] William Sharpe's ratio, from 1966, divides the return above a safe rate by its volatility, the usual size of the swings around the average.[^sharpe] A month 10% up adds to volatility as much as a month 10% down.

The ratio named after Frank Sortino, of the Pension Research Institute, keeps the same return and changes the measure of risk. It was made, in the words of a CFA Institute review, because "large positive performance deviations should not be penalized in the same way as large negative performance deviations".[^kidd] It divides the extra return by the downside deviation, which only counts the months that fell short of a target, here the Treasury bill rate. Terry Young proposed another measure in 1991, in the trade magazine Futures. His Calmar ratio, named after his newsletter California Managed Accounts Reports, divides the average yearly return of the last 36 months by the deepest fall from a high in those months.

If returns are spread evenly around their average, as in a normal distribution, the downside deviation follows from the average and the volatility, so the Sortino ratio follows from the Sharpe ratio. It is about 1.4 times the Sharpe ratio when that is close to zero, and a little more as the Sharpe ratio rises, about 1.6 times at the levels of shares. The two can then only rank investments differently when some of them have lopsided returns, with large losses and small gains or the other way around.

## Forty Industries Ranked Almost the Same Way

Kenneth French's 49 US industry portfolios hold 40 with returns for every month since 1927, from tobacco and pharmaceuticals to coal and real estate.[^french] Ranked on both ratios, they lined up almost on a straight line:

{% capture code_rank %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

industries = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly", rounding=None)
factors = toolkit.performance.get_factor_returns(["RF"], period="monthly", rounding=None)

# the 40 industries with returns for every month from 1927 to 2025
industries = industries.loc["1927-01":"2025-12"].dropna(axis=1)
bill = factors["RF"].loc["1927-01":"2025-12"]
excess = industries.sub(bill, axis=0)


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)


def sortino(x):
    return x.mean() / np.sqrt((np.minimum(x, 0) ** 2).mean()) * np.sqrt(12)


def calmar(returns):
    level = np.concatenate([[1.0], np.cumprod(1 + np.asarray(returns, dtype=float))])
    worst = (level / np.maximum.accumulate(level) - 1).min()
    return (level[-1] ** (12 / len(returns)) - 1) / abs(worst)


ratios = pd.DataFrame({"Sharpe": excess.apply(sharpe), "Sortino": excess.apply(sortino), "Calmar": industries.apply(calmar)})
print(ratios.sort_values("Sharpe", ascending=False))
print(ratios.rank(ascending=False).corr(), (ratios["Sortino"] / ratios["Sharpe"]).describe())

# of the ten best in each three-year block, how many were among the ten best in the next
blocks = [slice(f"{year}-01", f"{year + 2}-12") for year in range(1927, 2026, 3)]
for name, ratio, data in [("Sharpe", sharpe, excess), ("Sortino", sortino, excess), ("Calmar", calmar, industries)]:
    best = [set(data.loc[block].apply(ratio).nlargest(10).index) for block in blocks]
    print(name, np.mean([len(a & b) for a, b in zip(best, best[1:])]))

# shares, ten-year Treasuries, gold and a 60/40 mix, 1972 to 2025
economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None)
gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)

shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
gold.index = pd.PeriodIndex(gold.index.astype(str), freq="M")
rate = shiller["Long Interest Rate"]
half = rate / 2

assets = pd.DataFrame({
    "US shares": (shiller["Real Total Return Price"] * shiller["Consumer Price Index"]).pct_change(),
    "10-year Treasuries": rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12,
    "Gold": gold.pct_change(),
}).loc["1972-01":"2025-12"]
assets["60/40 mix"] = 0.6 * assets["US shares"] + 0.4 * assets["10-year Treasuries"]
assets_excess = assets.sub(factors["RF"].loc["1972-01":"2025-12"], axis=0)
inflation = shiller["Consumer Price Index"].pct_change().loc["1972-01":"2025-12"]
real = (1 + assets).div(1 + inflation, axis=0) - 1

print(pd.DataFrame({
    "Sharpe": assets_excess.apply(sharpe), "Sortino": assets_excess.apply(sortino),
    "Calmar": assets.apply(calmar), "Calmar after inflation": real.apply(calmar),
}))
```
{% endcapture %}
{% include ft-chart.html id="sct-rank" src="/assets/data/article-charts.json" label="Sharpe ratio against the Sortino and Calmar ratios of 40 US industry portfolios, 1927 to 2025, and of four asset classes, 1972 to 2025" code=code_rank mcp="What were the monthly returns of the tobacco, pharmaceuticals and real estate portfolios among Kenneth French's 49 value-weighted US industry portfolios from 1927 to 2025, and the one-month Treasury bill rate in the same months?" %}

**Nine of the ten industries with the best Sharpe ratio were also among the ten best on the Sortino ratio, and no industry moved more than six places out of 40.** Tobacco came first on both. For every industry the Sortino ratio was within about a tenth of what evenly spread returns with the same Sharpe ratio would give, which is why the points sit so close to a line. The Calmar ratio kept nine of the ten best too.

The same held for whole asset classes. From 1972 to 2025 a 60/40 mix of shares and Treasuries had the best Sharpe ratio, followed by US shares, gold and ten-year Treasuries, and the Sortino ratio kept that order. It only widened the lead of gold over bonds, because the large months of gold were mostly gains. Over three-year stretches the two ratios agreed just as closely as over the full century.

## Momentum Fell Behind Once Only Losses Counted

Momentum is the textbook case of lopsided returns. It gains a little in most months and loses a lot in a few, when the shares that had fallen the most rebound all at once. Value, which buys shares that are cheap against their book value and sells the expensive ones, often gains in exactly those months. Over the whole century the Sortino ratio moved the two in opposite directions:

{% capture code_mom %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "HML", "MOM"], period="monthly", rounding=None)
factors = factors.loc["1927-01":"2025-12"].rename(columns={"Mkt-RF": "Market", "HML": "Value", "MOM": "Momentum"})


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)


def sortino(x):
    return x.mean() / np.sqrt((np.minimum(x, 0) ** 2).mean()) * np.sqrt(12)


without_1932 = factors.drop(pd.PeriodIndex(["1932-07", "1932-08"], freq="M"))

for name, data in {"1927 to 2025": factors, "Without July and August 1932": without_1932, "1940 to 2025": factors.loc["1940-01":]}.items():
    print(name, pd.DataFrame({"Sharpe": data.apply(sharpe), "Sortino": data.apply(sortino)}), sep="\n")

print((1 + factors.loc["1932-07":"1932-08"]).prod() - 1)
```
{% endcapture %}
{% include ft-chart.html id="sct-mom" src="/assets/data/article-charts.json" label="Sharpe and Sortino ratios of the US market, value and momentum factors, 1927 to 2025, with and without July and August 1932" code=code_mom mcp="What were Kenneth French's monthly US market, HML and momentum factor returns from 1927 to 2025, and what were they in July and August 1932?" %}

**Momentum and the market both had a Sharpe ratio of 0.45, and on the Sortino ratio momentum fell to 0.59 against 0.68 for the market.** Value went the other way. Its Sharpe ratio was a quarter below that of momentum, and its Sortino ratio was level with it. Here counting only the losses did what Sortino meant it to do, and marked the strategy with the crashes as the riskier one.

The crashes that made the difference came in the summer of 1932, when the Great Depression reached its low and shares then jumped. The shares that had fallen the most rose the most, so the momentum portfolio, which had sold them, lost about three quarters of its value in two months, and value gained about as much.

## The Same Pattern Held in Other Markets

The US could be an exception, so I compared the same three factors in Europe, Japan and Asia Pacific outside Japan from 1991 to 2025. Because the factors had different Sharpe ratios, I set each Sortino ratio against the one that evenly spread returns with the same Sharpe ratio would have, from the US since 1927 to Asia Pacific since 1991:

{% capture code_reg %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def sharpe(x):
    return x.mean() / x.std() * np.sqrt(12)


def sortino(x):
    return x.mean() / np.sqrt((np.minimum(x, 0) ** 2).mean()) * np.sqrt(12)


multiples = {}
for region in ["United States", "Europe", "Japan", "Asia Pacific ex Japan"]:
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "HML", "MOM"], region=region, period="monthly", rounding=None)
    factors = factors.loc["1991-01":"2025-12"].rename(columns={"Mkt-RF": "Market", "HML": "Value", "MOM": "Momentum"})
    multiples[region] = factors.apply(sortino) / factors.apply(sharpe)

print(pd.DataFrame(multiples).T)
```
{% endcapture %}
{% include ft-chart.html id="sct-reg" src="/assets/data/article-charts.json" label="Sortino ratio as a multiple of the Sharpe ratio for the market, value and momentum factors in four regions, 1991 to 2025" code=code_reg mcp="What were Kenneth French's monthly market, HML and momentum factor returns for Europe, Japan and Asia Pacific ex Japan from January 1991 to December 2025?" %}

**In every region the Sortino ratio of momentum came out 5% to 20% below what evenly spread returns would give, and that of value at or above it.** The market was a little below in most of them. The gaps were modest, though, and they only changed a ranking where two strategies were close on the Sharpe ratio to begin with. In Asia Pacific outside Japan, momentum and value had about the same Sharpe ratio, and value came out well ahead on the Sortino ratio, 1.21 against 0.93.

## The Calmar Ratio Rests on One Fall

The Calmar ratio adds the depth of the worst fall, which matters to anyone who has to sit through it. Its weakness is that a single fall decides it. Measured the way Young did, over 36 months, the US stock market's ratio swung widely:

{% capture code_cal %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly", rounding=None)
market = (factors["Mkt-RF"] + factors["RF"]).loc["1927-01":"2025-12"]


def calmar(returns):
    level = np.concatenate([[1.0], np.cumprod(1 + np.asarray(returns, dtype=float))])
    worst = (level / np.maximum.accumulate(level) - 1).min()
    return (level[-1] ** (12 / len(returns)) - 1) / abs(worst)


# Young's definition: the last 36 months, recalculated every month
rolling = market.rolling(36).apply(calmar, raw=True).dropna()
print(rolling.median(), (rolling < 0).mean(), rolling.idxmax(), rolling.max())

# the median over longer records, a window starting each January
for years in (3, 5, 10, 20, 50):
    values = [calmar(market.iloc[i:i + 12 * years]) for i in range(0, len(market) - 12 * years + 1, 12)]
    print(years, np.median(values))
print("1927 to 2025", calmar(market))
```
{% endcapture %}
{% include ft-chart.html id="sct-cal" src="/assets/data/article-charts.json" label="Calmar ratio of the US stock market over rolling 36-month windows, 1929 to 2025" code=code_cal mcp="What were Kenneth French's monthly US market excess returns and one-month Treasury bill rates from 1927 to 2025?" %}

**Over 36 months the Calmar ratio of the US market ran from below zero to more than 6, around a middle value of 0.74.** It was below zero in about one window in six, whenever the three years as a whole lost money. The highest value, in the three years to April 1956, came from a stretch in which the market never fell more than about 4% from a high, so a small number at the bottom of the ratio made it jump.

The ratio describes one episode. At the end of 2002, three years into the fall that followed the dot-com bubble, the market's ratio was below zero. Five years later, just before the financial crisis of 2008, it was close to 1.8. Neither number said much about the three years that came next.

## Where It Misleads

### Two Months of 1932 Made Most of the Momentum Gap

Without July and August 1932, the Sharpe ratio of momentum rose from 0.45 to 0.57, and its Sortino ratio stayed about as far ahead of the market's as its Sharpe ratio was. From 1940 onward momentum and the market had the same Sortino ratio, even with the momentum crash of the spring of 2009 in the data, when shares rebounded from the low of the financial crisis. The direction held in every region, but in the US the size of the penalty rests on one summer.

### A Longer Record Gives a Lower Calmar Ratio

The deepest fall grows with the length of the record and the yearly return does not, so the Calmar ratio shrinks as the record gets longer. For the US market the median over three years was 0.74, over ten years 0.37 and over the full 99 years 0.12. The Calmar ratio of a fund with three years of history can't be set against that of a fund with ten. It only compares funds over windows of the same length. The [maximum drawdown article](/articles/maximum-drawdown) shows how much of the worst fall a short record misses.

### Before Inflation, Bonds Beat Shares on the Calmar Ratio

From 1972 to 2025 the Calmar ratio put ten-year Treasuries slightly ahead of US shares, while the Sharpe ratio of shares was almost twice that of bonds. The bond's worst fall before inflation was a quarter, from 2020 to 2023, when the Federal Reserve raised rates faster than in four decades. After inflation the bond lost 44% between 1972 and 1981, when prices rose by double digits in several years, and its Calmar ratio fell to 0.05 against 0.13 for shares. Measured before inflation, the Calmar ratio of a bond misses the loss that mattered most.

## What This Means for Fund Selection

The textbook point holds. Investors fear losses more than they value gains of the same size, and a measure of risk should reflect that. For investments whose returns are about as large on the way up as on the way down, which was almost every industry and asset class here, the Sharpe ratio already captures that, and the Sortino ratio adds little except a larger number.

**At the Sharpe ratios of shares, a Sortino ratio comes out at about one and a half times the Sharpe ratio, so a high Sortino ratio says little by itself. What says more is whether it is higher or lower than evenly spread returns with the same Sharpe ratio would give.** Well below points to a strategy whose large months are losses, as with momentum, and well above to a strategy whose large months are gains. Next to that, I would read the Calmar ratio of every fund over the same window, and for bonds after inflation.

None of the three ratios is a forecast. Of the ten industries with the best ratio in one three-year stretch, about three were still among the best ten in the next one on each of the measures, hardly more than chance would give. The ratios describe the risk an investment had, and the ranking they give is only as stable as the returns behind it.

[^markowitz]: [Harry Markowitz, Portfolio Selection, Journal of Finance (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"}
[^sharpe]: [William F. Sharpe, Mutual Fund Performance, Journal of Business (1966)](https://doi.org/10.1086/294846){:target="_blank"}
[^kidd]: [Deborah Kidd, The Sortino Ratio: Is Downside Risk the Only Risk that Matters?, CFA Institute (2012)](https://rpc.cfainstitute.org/-/media/documents/code/gips/the-sortino-ratio.pdf){:target="_blank"}
[^french]: [Kenneth R. French, Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}

### Data and method

**Source:** Kenneth French's Data Library: the 49 value-weighted US industry portfolios, the US market, value (HML) and momentum factors and the one-month Treasury bill, monthly from January 1927 to December 2025, and the market, value and momentum factors of Europe, Japan and Asia Pacific ex Japan from January 1991. Robert Shiller's monthly US stock market data (total return of the S&P Composite, ten-year Treasury yield, consumer price index) and the World Bank's monthly gold price, used from January 1972 to December 2025.

**How the series are built:** the industry returns include dividends and are value-weighted. Nine of the 49 industries start after January 1927 (among them software, health care and gold) and are left out, leaving 40. Value and momentum are long-short portfolios, so their returns are already above a cash rate, and for the Calmar ratio of a total return the bill rate is added back. US shares from 1972 are Shiller's total return before inflation, the bond is a ten-year Treasury bought at par each month at Shiller's yield and sold a month later, and the 60/40 mix is rebalanced every month.

**What I did to it:** the Sharpe ratio is the average monthly return above the Treasury bill divided by its standard deviation, and the Sortino ratio the same average divided by the downside deviation, the square root of the average squared shortfall below the bill rate with the other months counted as zero. Both are multiplied by the square root of 12. The Calmar ratio is the compound yearly return divided by the deepest fall from a high, over the full period or over 36 months as Young defined it. Evenly spread returns are a normal distribution with the same monthly average and volatility, whose downside deviation below the bill rate has a closed form, so each Sortino ratio can be set against the one such returns would have. Rankings are compared with the rank correlation, 0.98 between Sharpe and Sortino and 0.97 between Sharpe and Calmar for the 40 industries, and in the 33 three-year blocks from 1927 the median was 0.99 and 0.95. For the three-year comparison of the ten best, chance would keep 2.5 of ten.

**Limits:** monthly returns hide moves within the month, and a Sharpe ratio on yearly returns, as in the [Sharpe ratio article](/articles/sharpe-ratio-history), comes out at different values. The industries are all US shares that fell together in the same crashes, which pushes their rankings towards agreement. Where the average return above bills is negative, a larger swing makes both ratios less negative, which is why rankings in losing stretches mean little. In 4 of the 33 three-year blocks most industries had a negative ratio. Momentum is French's published momentum factor. The version built from his six size and momentum portfolios, used in the [momentum article](/articles/momentum-crash-2009), has lower ratios (a Sharpe ratio of 0.34 and a Sortino ratio of 0.44 from 1927) but the same shortfall against even returns. Young's definition of the Calmar ratio is taken from accounts of his 1991 article, which I could not open. The returns are before costs and taxes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Kenneth French's portfolios and factors, Shiller's data and the World Bank's commodity prices directly, and has the [Sortino](/projects/financetoolkit/docs/performance/sortino-ratio) and [Calmar](/projects/financetoolkit/docs/performance/calmar-ratio) ratios for any ticker. The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [Sharpe ratios across assets](/articles/sharpe-ratio-history), [maximum drawdown](/articles/maximum-drawdown) and [momentum and its crashes](/articles/momentum-crash-2009).

**Further reading:** William F. Sharpe, [The Sharpe Ratio](https://web.stanford.edu/~wfsharpe/art/sr/sr.htm){:target="_blank"} (Journal of Portfolio Management, 1994). Kent Daniel and Tobias J. Moskowitz, [Momentum Crashes](https://www.nber.org/papers/w20439){:target="_blank"} (NBER Working Paper 20439, later Journal of Financial Economics, 2016).

{% include ft-charts-script.html %}
