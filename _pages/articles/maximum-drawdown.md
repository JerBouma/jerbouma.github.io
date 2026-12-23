---
title: "Maximum Drawdown: What Volatility Missed in Bonds and Gold"
seo_title: "Maximum Drawdown vs Volatility: Shares, Bonds and Gold"
date: 2034-03-28 15:00:00 +0200
last_modified_at: 2034-03-28
permalink: /articles/maximum-drawdown
excerpt: "After inflation, ten-year Treasuries lost 58% from 1940 to 1981 while swinging less than half as much as shares. Their worst fall, and that of gold, was far deeper than their volatility implied, because the losing years were bunched together."
description: "Maximum drawdown vs volatility: after inflation, 10-year Treasuries fell 58% from 1940 to 1981, far more than their volatility implied. Shares, gold and 16 markets."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Volatility, the standard yardstick of risk, treats every year as if it had nothing to do with the one before. The deepest fall an investor sits through also depends on how the bad years line up."
key_points:
  - "US shares were riskier than Treasury bonds on both measures: from 1928 to 2025 they swung more than twice as much from year to year, and their worst fall after inflation, 77% from 1929 to 1932, was the deeper one."
  - "Bonds still lost 58% after inflation from 1940 to 1981, far more than their swings implied: the same years in a random order gave a typical worst fall of 39%. Gold lost 83% from 1980 to 2001."
  - "Before inflation the bond's worst fall was a quarter. In 12 of 16 markets from 1950 to 2020, bonds fell further than at least nine in ten random orders of their own years, against 2 of 16 for shares."
  - "From 1972 the US bond fall looked ordinary, so the result rests on the inflation of the 1940s to the 1970s, and a ten-year record typically showed less than half of the worst fall."
cover:
  image: /assets/images/articles/maximum-drawdown/cover.jpg
  alt: "Painting of three people at the edge of white chalk cliffs above a blue sea, a woman in a red dress sitting on the left, a man crawling on the grass to look over the edge and a man in a dark coat standing against a tree on the right."
  credit: "Chalk Cliffs on Rügen, Caspar David Friedrich, 1818, public domain (Museum Oskar Reinhart, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Caspar_David_Friedrich_-_Kreidefelsen_auf_R%C3%BCgen_(Museum_Oskar_Reinhart).jpg"
  position: "50% 65%"
  creator: "Caspar David Friedrich"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A ten-year US Treasury bond, bought in the autumn of 1940 and rolled over every month with its interest reinvested, had lost 58% of its value after inflation by September 1981. In no single year of those four decades did it lose more than about 14%, and over the whole period from 1928 its yearly returns swung less than half as much as those of shares. The old value was only reached again in 1986.

Does volatility tell you how far an investment can fall? For US shares it roughly did. For bonds and gold it did not: their worst falls after inflation went far deeper than the same returns in a random order would give, because their losing years were bunched together. Shares were still the riskier holding by both measures, with larger swings and a deeper worst fall, as the textbooks say.

That matters for anyone who sets a risk limit or a stress test from volatility. A measure of how much returns swing says nothing about whether the losses come in a run, and a run of losses is what makes a deep fall. I use Robert Shiller's monthly US data from 1928 to 2025, the World Bank's gold price from 1972 and the long-run returns of 16 markets from 1950 to 2020.

## Volatility Was Meant to Say How Far a Portfolio Can Fall

Harry Markowitz made the variance of returns the measure of risk in 1952, and volatility, its square root, became the number most risk reports start with.[^markowitz] The maximum drawdown is the other number many investors look at: the largest fall from a high to a later low, or in the words of Malik Magdon-Ismail and his co-authors, "the largest drop from a peak to a bottom".[^magdon] They worked out in 2004 what that fall should be when prices follow a random walk, where each return has nothing to do with the one before. The expected worst fall then follows from three things only: the average return, the volatility and the length of the period. Two investments with the same return and the same volatility should, over the same years, see about the same worst fall.

After inflation, with interest and dividends reinvested, the worst falls were these:

{% capture code_dd %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None)
gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)

shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
gold.index = pd.PeriodIndex(gold.index.astype(str), freq="M")
inflation = shiller["Consumer Price Index"].pct_change()

# a ten-year Treasury bought at par each month at Shiller's yield and sold a month later
rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

real = pd.DataFrame({
    "US shares": shiller["Real Total Return Price"].pct_change(),
    "10-year Treasuries": (1 + bonds) / (1 + inflation) - 1,
    "Gold": (1 + gold.pct_change()) / (1 + inflation) - 1,
}).loc[:"2025-12"]


def drawdown(returns):
    value = (1 + returns).cumprod()
    return value / value.cummax().clip(lower=1) - 1


shares_and_bonds = real[["US shares", "10-year Treasuries"]].loc["1928-01":].apply(drawdown)
from_1972 = real.loc["1972-01":].apply(drawdown)

# volatility of calendar-year returns, and the deepest fall
def yearly_volatility(returns):
    return ((1 + returns).groupby(returns.index.year).prod() - 1).std()


volatility = {
    "US shares": yearly_volatility(real["US shares"].loc["1928-01":]),
    "10-year Treasuries": yearly_volatility(real["10-year Treasuries"].loc["1928-01":]),
    "Gold": yearly_volatility(real["Gold"].loc["1972-01":]),
}
print(volatility, shares_and_bonds.min(), from_1972.min())
```
{% endcapture %}
{% include ft-chart.html id="mxd-dd" src="/assets/data/article-charts.json" label="Fall from the previous high after inflation of US shares, 10-year Treasuries and gold, 1928 to 2025 and 1972 to 2025" code=code_dd mcp="Using Robert Shiller's monthly US stock market data from 1928 to 2025, what was the largest fall from a high in the real total return price of the S&P Composite, and when did it start and end? And what was the largest fall in the World Bank gold price after inflation from 1972 to 2025?" %}

**After inflation, shares fell 77% from 1929 to 1932, and bonds 58% from 1940 to 1981, although bonds swung less than half as much.** The fall in shares came in less than three years, from the 1929 crash to the depth of the Great Depression. The bond took 41 years to reach its low, in 1981, when Paul Volcker's Federal Reserve had pushed long-term yields above 15% to break inflation.

Gold, measured from 1972, after the dollar's link to gold had ended, swung even more than shares from year to year. From its peak of January 1980, when inflation and the Soviet invasion of Afghanistan drove the price to a record, it lost 83% after inflation by 2001. It regained that value only in early 2025.

## Shares Fell Roughly as Far as Their Swings Implied

One way to see whether volatility explains a fall is to keep every return and change only their order. I kept the months of each calendar year together and in order, put the years in a random order 5,000 times and measured the worst fall of each order. Every order has exactly the same volatility and the same average return, so if the order did not matter, the actual fall should look like a typical one:

{% capture code_shuf %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None)
gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)

shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
gold.index = pd.PeriodIndex(gold.index.astype(str), freq="M")
inflation = shiller["Consumer Price Index"].pct_change()

rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

real = pd.DataFrame({
    "US shares": shiller["Real Total Return Price"].pct_change(),
    "10-year Treasuries": (1 + bonds) / (1 + inflation) - 1,
    "Gold": (1 + gold.pct_change()) / (1 + inflation) - 1,
}).loc[:"2025-12"]


def max_drawdown(values):
    level = np.concatenate([[1.0], np.cumprod(1 + values)])
    return (level / np.maximum.accumulate(level) - 1).min()


rng = np.random.default_rng(1)
starts = {"US shares": "1928-01", "10-year Treasuries": "1928-01", "Gold": "1972-01"}
for name, start in starts.items():
    returns = real[name].loc[start:"2025-12"]
    years = [group.to_numpy() for _, group in returns.groupby(returns.index.year)]
    shuffled = np.array([max_drawdown(np.concatenate([years[i] for i in rng.permutation(len(years))])) for _ in range(5000)])
    actual = max_drawdown(returns.to_numpy())
    print(name, actual, np.median(shuffled), (shuffled <= actual).mean())
```
{% endcapture %}
{% include ft-chart.html id="mxd-shuf" src="/assets/data/article-charts.json" label="Deepest fall after inflation with the calendar years in a random order, US shares, 10-year Treasuries and gold" code=code_shuf mcp="In Robert Shiller's monthly data from 1928 to 2025, how far below its previous high did the real total return price of the S&P Composite stand each month, and what was the deepest point?" %}

For shares the actual fall of 77% was deeper than the typical order, which gave 64%, but about one order in fourteen went deeper still. The Depression was a rare run of bad years, and it could also simply be bad luck in the order. Volatility gave a fair idea of how far shares could fall.

**For bonds the typical order gave a worst fall of 39%, and only about two orders in a hundred went as deep as the 58% that happened.** Gold went the same way: the typical order lost 61%, against 83% in reality, and fewer than one order in a hundred went as deep. Gaps that large are too large to be chance. The losing years of bonds and gold were bunched together, and volatility, which treats each year on its own, has no way to see that.

## Inflation Took the Bond Down Year After Year

The bond never crashed. Its yield was about 2% in 1940, and inflation averaged almost 5% a year over the next four decades, with a jump in 1946, when price controls ended after the Second World War, and again in the 1970s. The yield also rose, to above 15% by 1981, and every rise cut the price of the bonds already held. The bond lost money after inflation in 24 of those 41 years, mostly by a few percent at a time, with a partial recovery in the first half of the 1960s. Many moderate losses bunched into a few decades give a low volatility and a deep fall at the same time.

Before inflation, the same bond's falls were far smaller:

{% capture code_nom %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None)
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
inflation = shiller["Consumer Price Index"].pct_change()

rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

returns = pd.DataFrame({"Before inflation": bonds, "After inflation": (1 + bonds) / (1 + inflation) - 1}).loc["1928-01":"2025-12"]
value = (1 + returns).cumprod()
drawdown = value / value.cummax().clip(lower=1) - 1

print(drawdown.min(), drawdown.idxmin())
```
{% endcapture %}
{% include ft-chart.html id="mxd-nom" src="/assets/data/article-charts.json" label="Fall of 10-year Treasuries from the previous high before and after inflation, 1928 to 2025" code=code_nom mcp="What was Robert Shiller's monthly ten-year US Treasury yield and consumer price index from 1940 to 1981?" %}

**Before inflation the bond's worst fall was a quarter, against 58% after inflation.** It came from 2020 to 2023, when the Federal Reserve raised rates faster than in four decades. The fall of 1940 to 1981 hardly showed on an account statement, which rose with almost every coupon. It only shows once the value is set against what the money could buy. That is why a drawdown of a bond measured before inflation tells so little about how much its owner really lost.

## Bonds in Other Markets Lost in Runs Too

The US could be an exception, so I ran the same test on the government bonds and shares of 16 markets from 1950 to 2020, on calendar years, after inflation in each market's own currency:

{% capture code_intl %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

bonds = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True, rounding=None)
shares = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None)


def max_drawdown(values):
    level = np.concatenate([[1.0], np.cumprod(1 + values)])
    return (level / np.maximum.accumulate(level) - 1).min()


rng = np.random.default_rng(16)
for name, data in {"Bonds": bonds, "Shares": shares}.items():
    data.index = [int(str(year)[:4]) for year in data.index]
    for country in data.columns:
        returns = data[country].astype(float).loc[1950:2020].dropna().to_numpy()
        shuffled = np.array([max_drawdown(rng.permutation(returns)) for _ in range(2000)])
        actual = max_drawdown(returns)
        print(name, country, round(actual, 3), round(np.median(shuffled), 3), (shuffled <= actual).mean())
```
{% endcapture %}
{% include ft-chart.html id="mxd-intl" src="/assets/data/article-charts.json" label="Deepest fall after inflation of government bonds and shares in 16 markets, actual and with the years in a random order, 1950 to 2020" code=code_intl mcp="What were the yearly real returns of government bonds in the 16 countries of the Jordà-Schularick-Taylor Macrohistory Database from 1950 to 2020?" %}

**In 12 of the 16 markets, bonds fell further than at least nine in ten random orders of their own years. For shares that happened in 2 of the 16.** The deepest bond falls, in Portugal, Spain, the United Kingdom, Norway, Italy and France, all ended between 1974 and 1983, after years of high inflation. In Germany and Switzerland, where inflation stayed low, the bond falls were small and about what their volatility implied.

The textbook ranking held all the same. In 15 of the 16 markets the worst fall of bonds was smaller than that of shares. Bonds lost more than their volatility suggested, but they did not become as risky as shares.

## Where It Misleads

### From 1972 the US Bond Fall Looked Ordinary

The US bond result rests on the two waves of inflation between the 1940s and 1981, after the war and in the 1970s. Starting the test in 1972 instead, the bond's worst fall after inflation was 44%, against 37% for a typical random order, and almost one order in five went deeper, a difference that could simply be chance. Shares from 1972 fell 52%, about what a random order gave. Gold, which the test only covers from 1972, stays the exception. A drawdown is one episode, and the test can only say something about the years that hold one.

### Ten Years of Data Show Part of the Worst Fall

The maximum drawdown also grows with the length of the record, which makes it hard to compare a fund with a short history against one with a long one:

{% capture code_roll %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data(rounding=None)
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
inflation = shiller["Consumer Price Index"].pct_change()

rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

real = pd.DataFrame({
    "US shares": shiller["Real Total Return Price"].pct_change(),
    "10-year Treasuries": (1 + bonds) / (1 + inflation) - 1,
}).loc["1928-01":"2025-12"]


def max_drawdown(values):
    level = np.concatenate([[1.0], np.cumprod(1 + values)])
    return (level / np.maximum.accumulate(level) - 1).min()


# the deepest fall within each 120-month window
windows = real.rolling(120).apply(max_drawdown, raw=True)
print(windows[windows.index.month == 12].median())

# daily closes against Shiller's monthly averages in early 2020
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-06-01", end_date="2020-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
print((close / close.cummax() - 1).min())
print(shiller["Price"].loc["2020-01":"2020-06"].min() / shiller["Price"].loc["2019-06":"2020-02"].max() - 1)
```
{% endcapture %}
{% include ft-chart.html id="mxd-roll" src="/assets/data/article-charts.json" label="Deepest fall after inflation within ten years of US shares and 10-year Treasuries, 1937 to 2025" code=code_roll mcp="What was the real total return price of the S&P Composite in Robert Shiller's monthly data from 1928 to 2025, and how far below its previous high did it stand each month?" %}

**In a typical ten-year stretch the deepest fall of shares after inflation was about 35%, less than half of the 77% of the full record.** For bonds it was about 14%, against 58%. A fund with ten years of history has often not yet met its worst case, and the shorter record makes it look safer than the asset it holds.

### Monthly Averages Hide the Worst Days

Next to that, how often the value is measured matters. In early 2020, as the pandemic spread, the S&P 500 fell 34% from its high in February to its low in March on daily closes. Shiller's monthly averages, which this article uses, show a fall of about 19%. Measured on months, the worst falls here are on the low side of what a holder saw from day to day.

## What This Means for a Risk Limit

The textbook view held up. Shares swung more than bonds and fell further at their worst, and over the full record from 1928 they earned far more after inflation for it. Volatility also gave a fair idea of how far shares could fall: their worst fall was deeper than a typical random order of the same years, but not by more than chance could explain.

**Volatility says how much an investment swings from one year to the next, and for bonds and gold the worst fall came from how the losing years bunched together, which volatility leaves out.** In my reading the cause for bonds was inflation, which came in two long waves, and the data in other markets fits that. The data shows the bunching of the losses, not its cause.

For a risk limit or a stress test, I would set the drawdown of bonds after inflation and on the longest data next to their volatility, and test whether the worst fall is larger than a random order of the same years gives. Where it is, volatility understates the risk and a limit built on it is too loose. The worst fall is still a single episode: from 1972 the US bond fall looked ordinary, and a record of ten years usually held less than half of it.

[^markowitz]: [Harry Markowitz, Portfolio Selection, Journal of Finance (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"}
[^magdon]: [Malik Magdon-Ismail, Amir F. Atiya, Amrit Pratap and Yaser S. Abu-Mostafa, On the Maximum Drawdown of a Brownian Motion, Journal of Applied Probability (2004)](https://www.cs.rpi.edu/~magdon/ps/journal/drawdown_journal.pdf){:target="_blank"}

### Data and method

**Source:** Robert Shiller's monthly US stock market data, January 1871 to December 2025 (the real total return price of the S&P Composite, the ten-year Treasury yield and the consumer price index); the World Bank's monthly average gold price in dollars, 1960 to 2025, used from January 1972; and yearly real total returns of government bonds and shares in 16 markets from the Jordà-Schularick-Taylor Macrohistory Database (R6), used from 1950 to 2020, where it ends.

**How the series are built:** Shiller's share returns are built from monthly averages of daily prices with dividends reinvested, after his consumer price index. The bond is a ten-year Treasury bought at par each month at Shiller's yield and sold a month later at the next month's yield, with a month of interest. Before 1953 his yields are yearly values spread over the months, which makes the monthly bond returns smoother than they were. Gold is the World Bank's monthly average, in whole dollars, set against the same price index. The 16 markets' returns are after inflation in each market's own currency.

**What I did to it:** the maximum drawdown is the largest fall of the value of $1 invested from its highest earlier value, measured at the end of each month (calendar years for the 16 markets). Volatility is the standard deviation of calendar-year returns: 19% for US shares and 9% for the bond from 1928 to 2025, 23% for gold from 1972. The random orders keep the twelve months of each calendar year together and in order and shuffle the years, 5,000 times per asset (2,000 per market for the 16 markets, which are yearly). Shuffling single months instead, with Kenneth French's month-end US market returns, puts the 1929 to 1932 fall of shares among the deepest 2% of orders: within the year, bad months bunched together too. Over the full record from 1871 the 16-market bond count rises to 15, but wars and the German hyperinflation of 1923 dominate it, which is why the test starts in 1950. The ten-year windows are the 120 months to each December. The daily comparison for 2020 uses the S&P 500's daily closes.

**Limits:** a maximum drawdown is one episode, so each asset gives a single observation, and the random orders can only say whether that one episode was unusual for its own returns. Monthly averages make falls look smaller than on daily closes. The bond is a model of a ten-year bond, not a traded fund, and leaves out costs and taxes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data, the World Bank's commodity prices and the Jordà-Schularick-Taylor returns directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it. Related articles: [how long the stock market took to recover](/articles/stock-market-recovery-time), [Sharpe ratios across assets](/articles/sharpe-ratio-history) and [bear markets since 1928](/articles/bear-market-history).

**Further reading:** Harry Markowitz, [Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"} (Journal of Finance, 1952). Malik Magdon-Ismail, Amir F. Atiya, Amrit Pratap and Yaser S. Abu-Mostafa, [On the Maximum Drawdown of a Brownian Motion](https://doi.org/10.1239/jap/1077134674){:target="_blank"} (Journal of Applied Probability, 2004).

{% include ft-charts-script.html %}
