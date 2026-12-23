---
title: "The Rebalancing Bonus: Does Rebalancing Add Return?"
seo_title: "Rebalancing Bonus: A 60/40 Portfolio Tested Since 1871"
date: 2030-12-17 15:00:00 +0100
last_modified_at: 2028-03-02
permalink: /articles/rebalancing-bonus
excerpt: "Rebalancing a 60/40 portfolio every year earned a small bonus of about 0.4 points a year over 155 years. Its main gain was the risk it kept: left alone, the portfolio became almost all shares and fell much further in crashes."
description: "Does rebalancing add return? A US 60/40 portfolio from 1871 to 2025 and 16 markets since 1900 show a small bonus of about 0.4 points a year, and a much larger effect on risk."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Rebalancing means selling what went up and buying what went down. It keeps the mix you chose, but does it also earn something? I tested it on a 60/40 portfolio over 155 years and in 16 markets over a century."
key_points:
  - "Rebalancing is first about risk. Left alone, a US portfolio that started at 60% shares and 40% bonds in 1871 held almost only shares by 1929, and it fell 77% in the crash that followed, against 60% for the one rebalanced every January."
  - "Rebalancing also earned a small bonus, about 0.4 points a year more than the average of its two parts, as David Booth and Eugene Fama's formula predicts."
  - "With the same average share in stocks, rebalancing beat leaving the portfolio alone in nine of ten 20-year spans and in 15 of 16 markets, by a few tenths of a point a year."
cover:
  image: /assets/images/articles/rebalancing-bonus/cover.jpg
  alt: "Painting of a pale London market square with a weigh house among pink and violet houses, horse-drawn carts, a woman walking a dog and a man sweeping in the foreground."
  credit: "Robert Polhill Bevan, The Weigh House, Cumberland Market, about 1914, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Robert_Polhill_Bevan_-_The_Weigh_House,_Cumberland_Market_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Robert Polhill Bevan"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

A US portfolio that started in 1871 with 60% in shares and 40% in ten-year Treasury bonds, and was set back to that mix every January, returned 7.9% a year to 2025. The same portfolio left alone returned more, 9.0% a year, but by the autumn of 1929, just before the Wall Street crash, it had 95% of its money in shares.

Does rebalancing add return? The textbook answer is that rebalancing is there to keep the risk you chose, and the record agrees: the portfolio left alone turned into a stock portfolio and fell much further in the big crashes. Its higher return was the pay for that extra risk. Next to that, rebalancing earned something of its own, a small bonus of a few tenths of a point a year that showed up in almost every period and market I tested. A portfolio that started at the same 60/40 and was left alone did come out ahead when shares beat bonds by a wide margin for decades, because it held more and more shares.

I use Robert Shiller's monthly US share returns with dividends and ten-year Treasury yields from 1871 to 2025, and the yearly real returns of shares and government bonds in 16 markets from 1900 to 2020 from the Jordà-Schularick-Taylor database. The test covers fixed mixes of shares and bonds before taxes. It doesn't cover changing the mix on a market view, or other assets such as commodities.

## Left Alone, a 60/40 Portfolio Became a Stock Portfolio

William Bernstein gave the idea its name in [The Rebalancing Bonus: Theory and Practice](http://www.efficientfrontier.com/ef/996/rebal.htm){:target="_blank"} (Efficient Frontier, 1996). Selling a little of the asset that rose and buying the one that fell earns something extra, he wrote. The gain is largest for assets that swing a lot and don't move in step. He also named the limit: a portfolio that is never rebalanced does better when one asset beats the other by more than about 5 percent a year over the long run. Shares beat bonds by close to that, and the untouched portfolio drifted toward them:

{% capture code_value %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's US stock market data: shares with dividends reinvested and the ten-year Treasury yield, monthly
shiller = economics.get_shiller_stock_market_data(rounding=None)
stocks = (shiller["Real Total Return Price"] * shiller["Consumer Price Index"]).pct_change()

# a ten-year Treasury bond bought at par each month at Shiller's yield
rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

returns = pd.DataFrame({"Stocks": stocks, "Bonds": bonds}).loc["1871-02":"2025-12"]


def follow(returns, weights, rule="january", band=None):
    """Monthly return of a portfolio set back to the weights every January, every third January,
    when a weight is more than band away ("band") or never, and its weights at the start of each month."""
    weights = np.asarray(weights, dtype=float)
    value, out, held = weights.copy(), [], []
    for i, (month, r) in enumerate(returns.iterrows()):
        current = value / value.sum()
        if i > 0 and ((rule == "january" and month.month == 1)
                      or (rule == "every third january" and month.month == 1 and month.year % 3 == 0)
                      or (rule == "band" and np.abs(current - weights).max() > band)):
            value, current = value.sum() * weights, weights
        held.append(current)
        start = value.sum()
        value = value * (1 + r.to_numpy())
        out.append(value.sum() / start - 1)
    return pd.Series(out, index=returns.index), pd.DataFrame(held, index=returns.index, columns=returns.columns)


rebalanced, rebalanced_weights = follow(returns, [0.6, 0.4])
left_alone, left_alone_weights = follow(returns, [0.6, 0.4], rule="never")

value = 100 * (1 + pd.DataFrame({"Rebalanced every January": rebalanced, "Never rebalanced": left_alone})).cumprod()
share_in_stocks = pd.DataFrame({"Rebalanced every January": rebalanced_weights["Stocks"], "Never rebalanced": left_alone_weights["Stocks"]})
fall_from_peak = value / value.cummax().clip(lower=100) - 1
```
{% endcapture %}
{% include ft-chart.html id="reb-value" src="/assets/data/article-charts.json" label="Value of 100 dollars in a US 60/40 portfolio of shares and ten-year Treasury bonds rebalanced every January and never rebalanced, and the share of each in stocks, February 1871 to December 2025" code=code_value mcp="What were the Real Total Return Price, the Consumer Price Index and the Long Interest Rate in Robert Shiller's US stock market data at the end of each year from 1871 to 2025?" %}

**Left alone, the portfolio had 95% of its money in shares by the 1929 crash and almost all of it by 2025.** Shares returned about twice as much a year as bonds, so over time they grew into a larger part of it. That is why it ended with five times the money of the rebalanced portfolio.

It paid for that in the crashes. From the peak in the autumn of 1929 to the low in the summer of 1932, the untouched portfolio lost 77% of its value and the rebalanced one 60%. Over the whole period its ups and downs from year to year were about half as large again as those of the rebalanced portfolio, close to those of shares alone.

The 1.1 points a year that the untouched portfolio earned more are therefore the return on the extra shares it held, and they came with the extra risk.

## Rebalancing Earned a Small Bonus, as the Formula Predicts

The way to measure the bonus comes from David Booth and Eugene Fama in [Diversification Returns and Asset Contributions](https://doi.org/10.2469/faj.v48.n3.26){:target="_blank"} (Financial Analysts Journal, 1992). A portfolio kept at fixed weights earns a little more per year than the average of what its parts earned, weighted the same way (here 60/40). The reason is that the portfolio swings less than its parts, and over many years a steadier return adds up to more than a jumpy one with the same average. The more the two assets swing and the less they move together, the larger the bonus. Robert Fernholz and Brian Shay had derived the same mechanism ten years earlier in [Stochastic Portfolio Theory and Stock Market Equilibrium](https://econpapers.repec.org/RePEc:bla:jfinan:v:37:y:1982:i:2:p:615-24){:target="_blank"} (Journal of Finance, 1982). For the US 60/40, the formula and the record agree:

{% capture code_bonus %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's US stock market data: shares with dividends reinvested and the ten-year Treasury yield, monthly
shiller = economics.get_shiller_stock_market_data(rounding=None)
stocks = (shiller["Real Total Return Price"] * shiller["Consumer Price Index"]).pct_change()

# a ten-year Treasury bond bought at par each month at Shiller's yield
rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

returns = pd.DataFrame({"Stocks": stocks, "Bonds": bonds}).loc["1871-02":"2025-12"]
MIX = np.array([0.6, 0.4])


def follow(returns, weights, rule="january"):
    """Monthly return of a portfolio set back to the weights every January, or never."""
    weights = np.asarray(weights, dtype=float)
    value, out = weights.copy(), []
    for i, (month, r) in enumerate(returns.iterrows()):
        if i > 0 and rule == "january" and month.month == 1:
            value = value.sum() * weights
        start = value.sum()
        value = value * (1 + r.to_numpy())
        out.append(value.sum() / start - 1)
    return pd.Series(out, index=returns.index)


def per_year(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def booth_fama(returns, weights=MIX):
    """Half the weighted average variance of the assets minus the variance of the portfolio, from calendar-year returns."""
    yearly = (1 + returns).groupby(returns.index.year).prod() - 1
    covariance = yearly.cov().to_numpy()
    return 0.5 * (weights @ np.diag(covariance) - weights @ covariance @ weights)


bonus = {}
for name, (start, end) in {"1871-1992": ("1871", "1992"), "1993-2025": ("1993", "2025"), "1871-2025": ("1871", "2025")}.items():
    part = returns.loc[start:end]
    average_of_parts = 0.6 * per_year(part["Stocks"]) + 0.4 * per_year(part["Bonds"])
    bonus[name] = {"Measured": per_year(follow(part, MIX)) - average_of_parts, "Booth and Fama formula": booth_fama(part)}
bonus = pd.DataFrame(bonus).T

return_per_year = pd.Series({
    "Stocks": per_year(returns["Stocks"]),
    "Bonds": per_year(returns["Bonds"]),
    "60/40 average of the two": 0.6 * per_year(returns["Stocks"]) + 0.4 * per_year(returns["Bonds"]),
    "Rebalanced every January": per_year(follow(returns, MIX)),
    "Never rebalanced": per_year(follow(returns, MIX, rule="never")),
})
```
{% endcapture %}
{% include ft-chart.html id="reb-bonus" src="/assets/data/article-charts.json" label="Return per year of US shares, ten-year Treasury bonds, their 60/40 average, a 60/40 portfolio rebalanced every January and one never rebalanced from 1871 to 2025, and the bonus above the average measured and from the Booth and Fama formula, 1871 to 1992 and 1993 to 2025" code=code_bonus mcp="What was the yearly growth of the Real Total Return Price in Robert Shiller's US stock market data from 1871 to 2025?" %}

**The rebalanced portfolio returned 7.9% a year, about 0.4 points more than the average of its parts, and the formula put the bonus at 0.4 as well.** Over 155 years that small difference added up: $100 grew to about $12.7 million, against about $6.9 million at the average return of its parts.

The bonus also held up in the years from 1993 to 2025, after the paper was published. That is to be expected, because the bonus is arithmetic and doesn't depend on investors overlooking something, so publishing it can't make it go away.

The bonus doesn't say that rebalancing beats leaving the portfolio alone. The untouched portfolio beat the average of its parts by far more, because it let the better asset grow. A fair comparison needs portfolios with the same risk.

## With the Same Risk, Rebalancing Won Nine Times in Ten

A fair test gives both portfolios the same share in stocks. For every 20-year span from 1871 to 2025, I took the average share in stocks the untouched portfolio had over those years and rebalanced a second portfolio every January to that share instead of to 60%. The two then carry about the same risk, and the rebalanced one came out ahead in almost every span:

{% capture code_spans %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's US stock market data: shares with dividends reinvested and the ten-year Treasury yield, monthly
shiller = economics.get_shiller_stock_market_data(rounding=None)
stocks = (shiller["Real Total Return Price"] * shiller["Consumer Price Index"]).pct_change()

# a ten-year Treasury bond bought at par each month at Shiller's yield
rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

returns = pd.DataFrame({"Stocks": stocks, "Bonds": bonds}).loc["1871-02":"2025-12"]


def follow(returns, weights, rule="january"):
    """Monthly return of a portfolio set back to the weights every January, or never, and its weights at the start of each month."""
    weights = np.asarray(weights, dtype=float)
    value, out, held = weights.copy(), [], []
    for i, (month, r) in enumerate(returns.iterrows()):
        current = value / value.sum()
        if i > 0 and rule == "january" and month.month == 1:
            value, current = value.sum() * weights, weights
        held.append(current)
        start = value.sum()
        value = value * (1 + r.to_numpy())
        out.append(value.sum() / start - 1)
    return pd.Series(out, index=returns.index), pd.DataFrame(held, index=returns.index, columns=returns.columns)


def per_year(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


spans = {}
for first in range(1871, 2007):
    part = returns.loc[f"{first}-01" if first > 1871 else "1871-02":f"{first + 19}-12"]
    left_alone, weights = follow(part, [0.6, 0.4], rule="never")
    rebalanced, _ = follow(part, [0.6, 0.4])
    # rebalanced to the average share in stocks the untouched portfolio had over the same 20 years
    share = weights["Stocks"].mean()
    same_share, _ = follow(part, [share, 1 - share])
    spans[f"{first}-{first + 19}"] = {
        "Same share in stocks": per_year(same_share) - per_year(left_alone),
        "Both start at 60/40": per_year(rebalanced) - per_year(left_alone),
        "Stocks minus bonds": per_year(part["Stocks"]) - per_year(part["Bonds"]),
    }
spans = pd.DataFrame(spans).T
```
{% endcapture %}
{% include ft-chart.html id="reb-spans" src="/assets/data/article-charts.json" label="Return per year of a rebalanced US portfolio above one left alone over 20-year spans from 1871-1890 to 2006-2025, with the same average share in stocks, and with both starting at 60/40 against how far stocks beat bonds" code=code_spans mcp="What was the Long Interest Rate in Robert Shiller's US stock market data at the end of each year from 1940 to 1965?" %}

**With the same share in stocks, rebalancing returned more in nine of ten 20-year spans, typically by about a third of a point a year.** That is the bonus Booth and Fama describe, measured against the alternative an investor really has.

Start both portfolios at 60/40 instead, and the untouched one ends up with a growing share in stocks. It then wins whenever shares run far ahead of bonds. In every 20-year span in which shares beat bonds by more than 5 points a year, leaving the portfolio alone returned more, as Bernstein's rule says. The widest gap came in the two decades from 1942, when shares boomed and bond yields slowly rose.

## Almost Every Market Shows the Same Bonus

The US is only one country, and its stock market did very well. The Jordà-Schularick-Taylor data give the yearly returns after inflation of shares and government bonds in 16 markets, including some that went through hyperinflation, war and revolution. With the same test, rebalanced every year to the same average share in stocks, the bonus turned up almost everywhere:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

# yearly real total returns of shares and long-term government bonds in 16 markets (Jorda-Schularick-Taylor)
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None).loc["1900":"2020"]
bonds = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True, rounding=None).loc["1900":"2020"]


def follow(returns, weights, rebalance=True):
    """Yearly return of a portfolio set back to the weights every year, or never, and its weights at the start of each year."""
    weights = np.asarray(weights, dtype=float)
    value, out, held = weights.copy(), [], []
    for i, (_, r) in enumerate(returns.iterrows()):
        if i > 0 and rebalance:
            value = value.sum() * weights
        held.append(value / value.sum())
        start = value.sum()
        value = value * (1 + r.to_numpy())
        out.append(value.sum() / start - 1)
    return pd.Series(out, index=returns.index), pd.DataFrame(held, index=returns.index, columns=returns.columns)


def per_year(x):
    return (1 + x).prod() ** (1 / len(x)) - 1


# a 60/40 portfolio per market: rebalanced to the average share in stocks of the untouched one, minus the untouched one
bonus = {}
for country in equity.columns:
    yearly = pd.DataFrame({"Stocks": equity[country], "Bonds": bonds[country]}).dropna()
    left_alone, weights = follow(yearly, [0.6, 0.4], rebalance=False)
    share = weights["Stocks"].mean()
    bonus[country] = per_year(follow(yearly, [share, 1 - share])[0]) - per_year(left_alone)
bonus = pd.Series(bonus).sort_values(ascending=False)

# 15 stock markets in equal parts from 1900 (Japan misses two years), rebalanced every year or never
markets = equity.dropna(axis=1)
equal = [1 / markets.shape[1]] * markets.shape[1]
rebalanced, _ = follow(markets, equal)
left_alone, weights = follow(markets, equal, rebalance=False)
share_in_2020 = weights.iloc[-1].sort_values(ascending=False)
average_market = np.mean([per_year(markets[country]) for country in markets])
```
{% endcapture %}
{% include ft-chart.html id="reb-markets" src="/assets/data/article-charts.json" label="Return per year of a rebalanced 60/40 portfolio above one left alone with the same average share in stocks in 16 markets from 1900 to 2020, and the share of each market at the start of 2020 in 15 stock markets held in equal parts from 1900 and never rebalanced" code=code_markets mcp="What were the yearly real total returns of equity in Portugal, France, Italy and the United States from 1970 to 1980, in the Jorda-Schularick-Taylor data?" %}

**With the same average share in stocks, rebalancing a 60/40 portfolio returned more in 15 of 16 markets from 1900 to 2020, typically by about a fifth of a point a year.** Sweden was the only exception, by a tiny margin. The largest bonus came in Portugal, where shares lost almost all of their real value after the Carnation Revolution of 1974, which ended the dictatorship and was followed by nationalisations, while bonds did not.

In a mix of stock markets only, the bonus mostly went missing. Fifteen stock markets held in equal parts from 1900 and rebalanced every year returned hardly more than the same portfolio left alone, because rebalancing kept topping up the markets that kept falling. Left alone, more than half of the money had moved to the United States and Australia by 2020, while France, Portugal and Italy, where shares earned little or nothing after inflation over 120 years, had shrunk to almost nothing.

## How Often to Rebalance Hardly Mattered

Rebalancing every January, every third January, or only when the share in stocks drifted 5 or 10 percentage points from 60% gave almost the same result:

{% capture code_rules %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's US stock market data: shares with dividends reinvested and the ten-year Treasury yield, monthly
shiller = economics.get_shiller_stock_market_data(rounding=None)
stocks = (shiller["Real Total Return Price"] * shiller["Consumer Price Index"]).pct_change()

# a ten-year Treasury bond bought at par each month at Shiller's yield
rate = shiller["Long Interest Rate"]
half = rate / 2
bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12

returns = pd.DataFrame({"Stocks": stocks, "Bonds": bonds}).loc["1871-02":"2025-12"]


def follow(returns, weights, rule="january", band=None, cost=0.0):
    """Monthly return of a portfolio set back to the weights every January, every third January,
    when a weight is more than band away ("band") or never, with a cost per dollar traded, and the share traded per year."""
    weights = np.asarray(weights, dtype=float)
    value, out, traded = weights.copy(), [], 0.0
    for i, (month, r) in enumerate(returns.iterrows()):
        current = value / value.sum()
        if i > 0 and ((rule == "january" and month.month == 1)
                      or (rule == "every third january" and month.month == 1 and month.year % 3 == 0)
                      or (rule == "band" and np.abs(current - weights).max() > band)):
            turnover = np.abs(current - weights).sum()
            traded += turnover
            value = value.sum() * (1 - turnover * cost) * weights
        start = value.sum()
        value = value * (1 + r.to_numpy())
        out.append(value.sum() / start - 1)
    return pd.Series(out, index=returns.index), traded / (len(returns) / 12)


def per_year(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


RULES = {"Every January": ("january", None), "Every third January": ("every third january", None),
         "When 5 points off": ("band", 0.05), "When 10 points off": ("band", 0.10), "Never": ("never", None)}
rules = {}
for name, (rule, band) in RULES.items():
    result, traded = follow(returns, [0.6, 0.4], rule, band)
    rules[name] = {"Return per year": per_year(result), "Volatility": result.std() * 12**0.5, "Traded per year": traded,
                   "Return after 0.2% per dollar traded": per_year(follow(returns, [0.6, 0.4], rule, band, cost=0.002)[0])}
rules = pd.DataFrame(rules).T
```
{% endcapture %}
{% include ft-chart.html id="reb-rules" src="/assets/data/article-charts.json" label="Return, volatility and share traded per year of a US 60/40 portfolio rebalanced every January, every third January, when 5 or 10 points off and never, February 1871 to December 2025" code=code_rules mcp="What were the Real Total Return Price and the Long Interest Rate in Robert Shiller's US stock market data at the end of each year from 1995 to 2025?" %}

**Every rule returned about 7.9% a year, against 9.0% for never rebalancing.** Waiting until the share in stocks was 10 points off meant about half as much trading as resetting every year, and trading costs barely changed any of the results. The choice of rule is a question of convenience and taxes, which this test leaves out: in a taxable account, selling the winner every year realises gains that holding would defer.

The fair comparison also uses something nobody knew at the time: the average share in stocks of the untouched portfolio, which is only known afterwards. It measures what rebalancing does at a given level of risk and is not a rule anyone could have followed. And a test against a portfolio that started at 60/40 and was then left alone will show rebalancing losing in any period where shares far outran bonds, which says more about how much stock risk paid than about rebalancing.

## What This Means for a Rebalancing Policy

Rebalancing is first a risk decision, and the record supports it. It kept a 60/40 portfolio at 60/40 for 155 years, while the same portfolio left alone was almost all shares by 1929 and fell 77% in the crash that followed. Comparing a rebalanced portfolio with one that drifted mixes two decisions, the mix and the rebalancing, and the drifted one's higher return is the price of its higher risk.

The bonus itself is real and small, a few tenths of a point a year. It held after Booth and Fama published, in 15 of 16 markets and after trading costs. In an assumption about future returns I would count it as a small plus, about the size of a fund's fee.

The picture changes in a long stretch in which one asset beats the other by more than about 5 points a year, as shares did in the two decades after the Second World War. The series to watch is the gap in return between the assets over 10 or 20 years, and how closely they move together. When that gap stays wide, a portfolio that also started at 60/40 and was left alone wins and rebalancing keeps the risk down at a cost.

### Data and method

**Source:** monthly US share prices with dividends, consumer prices and the ten-year Treasury yield from [Robert Shiller's US stock market data](https://shillerdata.com/){:target="_blank"}, January 1871 to December 2025, and yearly real total returns of shares and long-term government bonds in 16 markets from the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (R6), 1900 to 2020, where it ends.

**How the series is built:** the US share return is Shiller's total return index (the S&P Composite with dividends reinvested) in dollars. The bond return is that of a ten-year Treasury bond bought at par each month at Shiller's yield, held for a month and sold at the next month's yield. Shiller's values are monthly averages of daily prices, so they swing a little less than month-end values. The 16 markets' returns are in local currency after inflation.

**What I did to it:** each portfolio starts with fixed weights and is set back to them at the start of every January (every year for the 16 markets), every third January, when a weight is 5 or 10 points away, or never. The fair comparison rebalances to the average share in stocks the untouched portfolio had over the same span. The spans start every January from 1871 to 2006. The Booth and Fama formula uses calendar-year returns. Years without data are left out of the 16 markets: bonds in Belgium 1914 to 1919, Denmark and Switzerland 1915, Spain 1937 to 1940 and Germany 1944 to 1948, and Japan is left out of the equal-weight stock portfolio because it has no share returns for 1946 and 1947.

**Limits:** returns are before taxes and fees, and the US returns are before inflation. Trading costs are 0.2% per dollar traded where they are counted. The equal-weight portfolio of 15 stock markets uses real returns in each local currency, as if exchange rates had followed inflation, so no investor could have held it in exactly that form.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code and the MCP button a question about the data behind it.

**Further reading:** William Bernstein, [The Rebalancing Bonus: Theory and Practice](http://www.efficientfrontier.com/ef/996/rebal.htm){:target="_blank"} (Efficient Frontier, 1996), the piece that named the idea and drew the 5 percent line. David Booth and Eugene Fama, [Diversification Returns and Asset Contributions](https://doi.org/10.2469/faj.v48.n3.26){:target="_blank"} (Financial Analysts Journal, 1992), the formula for the bonus. Robert Fernholz and Brian Shay, [Stochastic Portfolio Theory and Stock Market Equilibrium](https://econpapers.repec.org/RePEc:bla:jfinan:v:37:y:1982:i:2:p:615-24){:target="_blank"} (Journal of Finance, 1982), the earlier mathematics.

{% include ft-charts-script.html %}
