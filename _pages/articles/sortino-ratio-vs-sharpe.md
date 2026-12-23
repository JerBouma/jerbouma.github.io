---
title: "Sortino and Calmar Ratios: What Counting Only Losses Changed"
seo_title: "Sortino Ratio vs Sharpe Ratio: Tested on US Returns Since 1927"
date: 2034-04-18 15:00:00 +0200
last_modified_at: 2034-04-18
permalink: /articles/sortino-ratio-vs-sharpe
excerpt: "Counting only the losses hardly changed which US industry, or which of shares, bonds and gold, looked best. It set back momentum, mostly because of two months in 1932, and the Calmar ratio flattered bonds until inflation was counted."
description: "Sortino ratio vs Sharpe ratio, and the Calmar ratio, tested on 40 US industries and the market, value and momentum since 1927, and on shares, bonds and gold."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "The Sharpe ratio counts a month of large gains as risk, just like a month of large losses. Frank Sortino's ratio and Terry Young's Calmar ratio look only at the losses. I checked how often that changes the verdict over a century of US returns."
key_points:
  - "The Sortino ratio, which counts only losing months, ranked 40 US industries almost exactly as the Sharpe ratio did: nine of the ten best were the same."
  - "It put momentum, a strategy with rare but deep crashes, about a seventh behind the US market, but two months in the summer of 1932 made most of that gap."
  - "The Calmar ratio, the return divided by the deepest fall, put Treasuries ahead of shares until inflation was counted. None of the three ratios told much about which industries would lead next."
cover:
  image: /assets/images/articles/sortino-ratio-vs-sharpe/cover.jpg
  alt: "Painting of six blind men in grey and brown cloaks walking in a line across a field, holding on to each other's sticks and shoulders, the two in front falling into a ditch, with a village church behind them."
  credit: "The Parable of the Blind Leading the Blind, Pieter Bruegel the Elder, 1568, Museo di Capodimonte, Naples, public domain (Web Gallery of Art, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pieter_Bruegel_the_Elder_-_The_Parable_of_the_Blind_Leading_the_Blind_-_WGA3511.jpg"
  position: "50% 30%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

The Sharpe ratio is the usual yardstick for a fund: the return above a safe rate, divided by how much the returns swing. It counts a month 10% up as risk, just like a month 10% down. Frank Sortino's ratio only counts the months that lose, which sounds closer to what an investor worries about.

Does measuring only the risk that hurts change the verdict? For almost every US industry and for shares, bonds and gold it did not, and the Sortino ratio put them in nearly the same order as the Sharpe ratio. It did set back momentum, a strategy that gains a little most of the time and now and then loses a lot, and two months of 1932 made most of that difference. Terry Young's Calmar ratio, which divides the return by the deepest fall, put bonds ahead of shares until inflation was counted.

That matters because funds are often presented with a high Sortino ratio, while for returns like those of shares it simply comes out at about one and a half times the Sharpe ratio. The test only asks whether these ratios rank investments differently. I use Kenneth French's US industry and factor returns from 1927 to 2025, his factors for other regions from 1991, and Robert Shiller's data and the World Bank's gold price from 1972. It doesn't cover option-selling or hedge fund strategies, whose returns can be far more lopsided than those of shares.

## Sortino and Young Counted Only the Losses

Harry Markowitz made the swings of returns the measure of risk in 1952,[^markowitz] and William Sharpe's ratio of 1966 divides the return above a safe rate by its volatility, the usual size of those swings.[^sharpe]

The ratio named after Frank Sortino, of the Pension Research Institute, keeps the same return and changes the measure of risk. It was made, in the words of a CFA Institute review, because "large positive performance deviations should not be penalized in the same way as large negative performance deviations".[^kidd] It divides the return above the Treasury bill rate by the size of the shortfalls only, the months that earned less than the bill. Terry Young's Calmar ratio, proposed in 1991 in the trade magazine Futures and named after his newsletter California Managed Accounts Reports, divides the yearly return of the last three years by the deepest fall from a high in those years.

When returns are about as large on the way up as on the way down, the size of the losses follows from the size of the swings, so the Sortino ratio follows from the Sharpe ratio. For investments like shares it comes out at about one and a half times the Sharpe ratio. **The two can only rank investments differently when some of them have lopsided returns, with large losses and small gains or the other way around.**

## Forty Industries Ranked Almost the Same Way

Kenneth French's US industry portfolios hold 40 industries with returns for every month since 1927, from tobacco and pharmaceuticals to coal and real estate.[^french] Ranked on both ratios, they lined up almost on a straight line:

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

**Nine of the ten industries with the best Sharpe ratio were also among the ten best on the Sortino ratio, and no industry moved more than six places.** Tobacco came first on both, and the Calmar ratio kept nine of the ten best too. The returns of every industry were close to even on the way up and down, so counting only the losses had little to change.

The same held for whole asset classes from 1972 to 2025. A 60/40 mix of shares and Treasuries came first on the Sharpe ratio, followed by US shares, gold and ten-year Treasuries, and the Sortino ratio kept that order. It only widened the lead of gold over bonds, because the big months of gold were mostly gains.

## Momentum Fell Behind Once Only Losses Counted

Momentum buys the shares that rose the most over the past year and sells those that fell the most. It gains a little in most months and loses a lot in a few, when the beaten-down shares rebound all at once. Over the century it had the same Sharpe ratio as the US stock market, and counting only the losses moved it behind:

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

**On the Sortino ratio momentum came out about a seventh behind the market, and value, which buys cheap shares and sells expensive ones, caught up with momentum.** That is what Sortino meant the ratio to do: mark the strategy with the crashes as the riskier one.

The worst of those crashes came in the summer of 1932, when the Great Depression reached its low and shares jumped. The shares that had fallen the most rose the most, so momentum, which had sold them, lost about three quarters of its value in two months, and value gained about as much.

## The Same Pattern Held in Other Markets

The US could be an exception, so I looked at the same strategies in Europe, Japan and Asia Pacific outside Japan from 1991 to 2025, each set against the Sortino ratio that evenly spread returns with the same Sharpe ratio would give. Below that level, the large months were mostly losses:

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

**In every region momentum came out below that level and value at or above it.** The gaps were modest, though, and only changed a ranking where two strategies were already close, as in Asia Pacific outside Japan, where value came out well ahead of momentum.

## The Calmar Ratio Rests on One Fall

The Calmar ratio looks at the depth of the worst fall, which matters to anyone who has to sit through it. Its weakness is that a single fall decides it. Measured the way Young did, over three years, the US stock market's ratio swung widely:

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

**Over three years the Calmar ratio of the US market ran from below zero to more than 6, around a middle value of about 0.7.** It was below zero in about one window in six, whenever the three years lost money, and it peaked in the three years to April 1956, when the market hardly fell at all, so the ratio was divided by a tiny number.

At the end of 2002, three years into the fall that followed the dot-com bubble, it was below zero. Five years later, just before the financial crisis of 2008, it was close to 1.8. Neither number said much about the three years that came next.

## Where It Misleads

### Two Months of 1932 Made Most of the Momentum Gap

**Without July and August 1932, momentum beat the market on both ratios, by about as much on one as on the other.** From 1940 onward the two had the same Sortino ratio, even with the momentum crash of 2009 in the data, when shares rebounded from the low of the financial crisis. The direction held in every region, but in the US the size of the penalty rests on one summer.

### A Longer Record Gives a Lower Calmar Ratio

**The deepest fall grows with the length of the record and the yearly return does not, so the Calmar ratio shrinks as the record gets longer.** For the US market it was about 0.7 over a typical three years and about 0.1 over the full century, so a fund with three years of history can't be set against one with ten. The [maximum drawdown article](/articles/maximum-drawdown) shows how much of the worst fall a short record misses.

### Before Inflation, Bonds Beat Shares on the Calmar Ratio

From 1972 to 2025 the Calmar ratio put ten-year Treasuries slightly ahead of US shares, while the Sharpe ratio of shares was almost twice that of bonds. Before inflation the bond's worst fall was a quarter, from 2020 to 2023, when the Federal Reserve raised rates faster than in four decades. **After inflation the bond lost almost half its value between 1972 and 1981, when prices rose by double digits in several years, and its Calmar ratio fell to less than half that of shares.** Measured before inflation, the Calmar ratio of a bond misses the loss that mattered most.

## What This Means for Fund Selection

Investors fear losses more than they value gains of the same size, and that still holds. But for investments whose returns are about as large on the way up as on the way down, which was almost every industry and asset class here, the Sortino ratio adds little to the Sharpe ratio except a larger number.

**A high Sortino ratio says little by itself, because it comes out at about one and a half times the Sharpe ratio anyway. What says more is whether it is higher or lower than evenly spread returns with the same Sharpe ratio would give.** Well below points to a strategy whose large months are losses, as with momentum, and well above to one whose large months are gains. Next to that, I would read the Calmar ratio of every fund over the same window, and for bonds after inflation.

None of the three ratios is a forecast. Of the ten industries with the best ratio in one three-year stretch, about three were still among the best ten in the next, hardly more than chance would give. The ratios describe the risk an investment had in the past, and their rankings change about as quickly as the returns behind them.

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
