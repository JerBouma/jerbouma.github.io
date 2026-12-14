---
title: "Do Stocks Get Safer Over Longer Horizons? 1871 to 2025"
seo_title: "Time Diversification: Are Stocks Safer Long Term?"
date: 2027-06-17 15:00:00 +0200
last_modified_at: 2027-06-17
permalink: /articles/time-diversification
excerpt: "From 1871 to 2025, US shares lost money after inflation in 31% of one-year periods and in one of 1,620 twenty-year periods. In 16 markets, 13% of twenty-year periods lost money."
description: "Are stocks safer in the long run? US data from 1871 to 2025 and 16 markets: 20-year losses after inflation were rare in the US, common elsewhere, and often large."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Holding more shares when the horizon is long rests on the idea that losses wash out over time. US history backs that up, but most other stock markets don't."
key_points:
  - "From 1871 to 2025, US shares lost money after inflation in 30.5% of one-year periods, 11.1% of ten-year periods and one of 1,620 twenty-year periods, against 23.9% of twenty-year periods for ten-year government bonds."
  - "The range of outcomes in money widened with the horizon: $1 became $0.42 to $2.51 after one year and $1.76 to $23.86 after 30, and insuring a return of at least the risk-free rate costs 7.2% of the money for one year and 38.0% for 30."
  - "In 16 markets from 1871 to 2020, 12.9% of twenty-year periods and 10.2% of thirty-year periods lost money after inflation, with France at 45% over 20 years; the average losing twenty-year period cost 43% of the money, against 15% for the average losing year."
cover:
  image: /assets/images/articles/time-diversification/cover.jpg
  alt: "Painting of a man standing in a small golden boat on fast, rough water between dark rocks, with storm clouds above and a calm sea under a yellow sky in the distance."
  credit: "The Voyage of Life: Manhood, Thomas Cole, 1842, public domain (National Gallery of Art, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Thomas_Cole_-_The_Voyage_of_Life_Manhood,_1842_(National_Gallery_of_Art).jpg"
  position: "40% 70%"
  creator: "Thomas Cole"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 1871 to 2025, US shares lost money after inflation in 30.5% of all one-year holding periods. Over twenty years that happened once in 1,620 periods, from June 1901 to June 1921, by 0.2% a year.

Do stocks get safer the longer you hold them? In US data the chance of a loss fell with every year added, to zero from 21 years, and shares trailed government bonds in 1.9% of twenty-year periods. Both fit what any textbook says: shares earn more than bonds over long periods, and patience makes a loss less likely. That still leaves a real chance of a loss outside the US: across 16 markets, 12.9% of twenty-year periods lost money after inflation.

This matters because the idea, called time diversification, is behind target-date funds, the glide paths of pension plans and the advice that young savers can carry more equity. The test here is only about time, with all the money in one country's stock market. It says nothing against spreading money over countries or asset classes, which is a different kind of diversification. I use Robert Shiller's monthly US stock market data from January 1871 to December 2025 and the yearly returns of 16 markets in the Jordà-Schularick-Taylor Macrohistory Database, 1871 to 2020.

## A Real Loss Over 20 Years Happened Once

Jeremy Siegel built the case on US returns back to 1802, in [The Equity Premium: Stock and Bond Returns Since 1802](https://doi.org/10.2469/faj.v48.n1.28){:target="_blank"} (Financial Analysts Journal, 1992) and then in his book Stocks for the Long Run (1994). Over long holding periods, shares had done better after inflation than bonds and lost money less often. The same test on Shiller's data counts how often a holding period of 1 to 30 years, started in any month, ended below where it began after inflation:

{% capture code_loss %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

# a ten-year government bond bought at par each month and sold a month later, after consumer prices
prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]
yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + yield_now / 12) ** -119
bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

shares = np.log(shiller["Real Total Return Price"].to_numpy())
bonds = np.log(((1 + bond_return.fillna(0)).cumprod() / prices).to_numpy())

# log returns over k years from every month
loss = {}
for years in range(1, 31):
    s, b = shares[12 * years:] - shares[: -12 * years], bonds[12 * years:] - bonds[: -12 * years]
    loss[years] = {"Shares lost": (s < 0).mean(), "Bonds lost": (b < 0).mean(), "Shares behind bonds": (s < b).mean()}
loss = pd.DataFrame(loss).T
```
{% endcapture %}
{% include ft-chart.html id="td-loss" src="/assets/data/article-charts.json" label="Share of holding periods of 1 to 30 years in which US shares and bonds lost money after inflation, 1871 to 2025" code=code_loss mcp="Using Robert Shiller's US stock market data, what were the real total return price of the S&P Composite index and the long interest rate at the end of each year from 1901 to 1921?" %}

**Shares lost money after inflation in 30.5% of one-year periods, 11.1% of ten-year periods and one of 1,620 twenty-year periods.** Bonds went the other way. A ten-year government bond lost money after inflation in 36.1% of one-year periods and still in 23.9% of twenty-year periods, because the inflation of the 1910s, 1940s and 1970s ate up the coupons for years on end.

Shares trailed bonds in 37.1% of single years and in 1.9% of twenty-year periods. On this record the long-run investor who held bonds for safety took the larger risk of losing purchasing power, which is the point Siegel made.

## The Worst Year Was a 58% Loss, the Worst 30 Years a Gain

The same periods can be read by their worst and best outcome. The return per year at both ends, for shares and bonds:

{% capture code_range %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]
yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + yield_now / 12) ** -119
bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

shares = np.log(shiller["Real Total Return Price"].to_numpy())
bonds = np.log(((1 + bond_return.fillna(0)).cumprod() / prices).to_numpy())

# the lowest and highest return per year over k years, from every month
extremes = {}
for years in range(1, 31):
    s, b = shares[12 * years:] - shares[: -12 * years], bonds[12 * years:] - bonds[: -12 * years]
    extremes[years] = {
        "Shares worst": np.exp(s.min() / years) - 1, "Bonds worst": np.exp(b.min() / years) - 1,
        "Shares best": np.exp(s.max() / years) - 1, "Bonds best": np.exp(b.max() / years) - 1,
    }
extremes = pd.DataFrame(extremes).T
```
{% endcapture %}
{% include ft-chart.html id="td-range" src="/assets/data/article-charts.json" label="Worst and best return per year after inflation of US shares and bonds over holding periods of 1 to 30 years, 1871 to 2025" code=code_range mcp="Using Robert Shiller's US stock market data, what was the real total return price of the S&P Composite index in June 1902, June 1931, June 1932, March 1999 and March 2009?" %}

**The worst single year cost shares 58.1% after inflation, from June 1931 to June 1932, and the worst 30 years still gained 1.9% a year.** The worst decade, March 1999 to March 2009, lost 5.9% a year, and from 21 years the worst outcome turned positive. For bonds the worst return per year also narrowed, but it stayed below zero at every horizon, at -2.6% a year over 20 years and -1.5% over 30.

This is the picture behind the usual chart in a client presentation: a funnel of returns per year that narrows as the horizon grows. But a return per year doesn't show what happens to the money itself.

## The Range of Outcomes in Money Kept Widening

Paul Samuelson objected to this reasoning before it became popular. In Risk and Uncertainty: A Fallacy of Large Numbers (Scientia, 1963) he argued that repeating a risky bet doesn't make the total safer: the chance of ending behind falls, but the amount you can lose grows. Zvi Bodie put a price on that in [On the Risk of Stocks in the Long Run](https://doi.org/10.2469/faj.v51.n3.1901){:target="_blank"} (Financial Analysts Journal, 1995): if stocks became less risky with time, "the cost of insuring against earning less than the risk-free rate of interest should decline as the investment horizon lengthens", and he showed "that the opposite is true". The end value of $1 in shares after inflation, in the worst and best period of each length:

{% capture code_wealth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from scipy.stats import norm

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

shares = np.log(shiller["Real Total Return Price"].to_numpy())

# what $1 became after k years, in the worst and best period, and the spread of the log return
wealth = {}
for years in range(1, 31):
    s = shares[12 * years:] - shares[: -12 * years]
    wealth[years] = {"Worst period": np.exp(s.min()), "Best period": np.exp(s.max()), "Spread": np.std(s, ddof=1)}
wealth = pd.DataFrame(wealth).T

# Bodie (1995): a put that makes shares earn at least the risk-free rate, as a share of the money invested
volatility = wealth.loc[1, "Spread"]
put_cost = pd.Series({years: norm.cdf(volatility * np.sqrt(years) / 2) - norm.cdf(-volatility * np.sqrt(years) / 2) for years in (1, 5, 10, 20, 30)})
```
{% endcapture %}
{% include ft-chart.html id="td-wealth" src="/assets/data/article-charts.json" label="Lowest and highest end value of one dollar in US shares after inflation over holding periods of 1 to 30 years, 1871 to 2025" code=code_wealth mcp="Using Robert Shiller's US stock market data, what was the real total return price of the S&P Composite index in June 1901, June 1921, September 1929 and September 1949?" %}

**After one year, $1 in shares ended between $0.42 and $2.51 after inflation; after 30 years, between $1.76 and $23.86.** Most of that widening is good news, because it sits on the side of the gains. The worst case improved too, although slowly: the worst ten years still lost 46% of the money. An investor with a long horizon was far less likely to lose, and at the same time far less sure of what the end amount would be.

Bodie's price follows from the same volatility. With the 18.1% a year of US shares, a put option that guarantees at least the risk-free return costs 7.2% of the money invested for one year, 22.6% for ten and 38.0% for 30, in the Black-Scholes model he used. A pension fund that holds shares and promises at least the risk-free return therefore pays more for that promise over 30 years than over ten.

## Most Other Markets Lost Money Over 20 Years

Siegel used the US record, and of the 16 markets in the Macrohistory Database the United States had the highest return from 1900 to 2000. The same count for all 16, with yearly returns after inflation in local currency:

{% capture code_markets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

# yearly real total returns on equity, used under the database's non-commercial licence
equity = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
equity.index = [int(str(year)[:4]) for year in equity.index]
log_returns = np.log1p(equity)

# share of 20-year and 30-year windows with a loss, only windows without a missing year
markets = pd.DataFrame({
    f"{years} years": (log_returns.rolling(years, min_periods=years).sum() < 0).sum() / log_returns.rolling(years, min_periods=years).sum().notna().sum()
    for years in (20, 30)
}).sort_values("20 years", ascending=False)
windows = {years: log_returns.rolling(years, min_periods=years).sum().stack() for years in (1, 10, 20, 30)}
pooled = {years: (window < 0).mean() for years, window in windows.items()}

# the part of the money lost in the average losing window
average_loss = {years: 1 - np.exp(window[window < 0]).mean() for years, window in windows.items()}
```
{% endcapture %}
{% include ft-chart.html id="td-markets" src="/assets/data/article-charts.json" label="Share of 20-year and 30-year periods with a loss after inflation in 16 stock markets, 1871 to 2020" code=code_markets mcp="Using the long-run asset returns of the Jorda-Schularick-Taylor Macrohistory Database (accept the non-commercial licence), what was the real total return on equity of France, Portugal, Italy, Germany and the United States in each year from 1911 to 1950?" %}

**Across the 16 markets, 12.9% of twenty-year periods and 10.2% of thirty-year periods lost money after inflation, and 13 of the 16 markets had at least one losing twenty-year period.** In France 45% of twenty-year periods lost money, in Portugal 34% and in Italy 33%. Only the United States, Australia and Denmark had none. Over 30 years, 11 of the 16 still had a loss somewhere, and France was below zero in 58% of its thirty-year windows.

The losses were also larger when the horizon was longer. The average losing year cost 15% of the money, the average losing twenty-year period 43%. The worst twenty years in Portugal lost 13.9% a year after inflation and in France 12.6%, which leaves less than a tenth of the starting amount. Many of the losing periods run through the world wars and the inflations that followed them. My reading is that an investor in Paris or Lisbon in 1900 had little reason to expect them more than one in New York did, which is why the US record is a poor guide on its own. Aizhan Anarkulova, Scott Cederburg and Michael O'Doherty reach the same kind of result with a broader sample of developed markets in [Stocks for the Long Run? Evidence from a Broad Sample of Developed Markets](https://doi.org/10.1016/j.jfineco.2021.06.040){:target="_blank"} (Journal of Financial Economics, 2022).

## Dividends and Seven Separate Periods Carry the US Result

The first trap is the dividend. The US result holds for a total return, with every dividend reinvested. The real price index alone lost money in 23.7% of twenty-year periods and 17.3% of thirty-year periods. The return per year over the next 20 years from every month, with and without dividends, against bonds:

{% capture code_rolling %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
shiller.index = shiller.index.astype(str)

prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].iloc[0]
yield_before, yield_now = shiller["Long Interest Rate"].shift(1), shiller["Long Interest Rate"]
discount = (1 + yield_now / 12) ** -119
bond_return = (yield_before / yield_now) * (1 - discount) + discount + yield_before / 12 - 1

levels = pd.DataFrame({
    "Shares with dividends": shiller["Real Total Return Price"],
    "Shares without dividends": shiller["Real Price"],
    "Bonds": (1 + bond_return.fillna(0)).cumprod() / prices,
})

# return per year over the next 20 years, by starting month
rolling = ((levels.shift(-240) / levels) ** (1 / 20) - 1).dropna()

# the same count after a yearly cost of 1% and 2%
log_twenty = np.log(levels["Shares with dividends"].shift(-240) / levels["Shares with dividends"]).dropna()
after_costs = {cost: (log_twenty - 20 * np.log1p(cost) < 0).mean() for cost in (0.01, 0.02)}
```
{% endcapture %}
{% include ft-chart.html id="td-rolling" src="/assets/data/article-charts.json" label="Return per year after inflation over the next 20 years of US shares with and without dividends and of bonds, by starting month, 1871 to 2005" code=code_rolling mcp="Using Robert Shiller's US stock market data, what were the real price and the real total return price of the S&P Composite index in January 1966, January 1982, January 1986 and January 2002?" %}

**Without dividends, 23.7% of twenty-year periods lost money after inflation, against one in 1,620 with them.** Next to that, costs eat into the result. A yearly charge of 1% raises the share of losing twenty-year periods to 1.7%, and 2% raises it to 6.5%. An investor who took the dividends out, or paid an active fee, had a far less safe twenty years than the headline suggests.

The second trap is the count itself. The 1,620 twenty-year periods overlap, and neighbouring months share 239 of their 240 months, so 155 years hold only seven separate twenty-year spans. The chart shows a handful of slow swings, and three of them came close to zero: the twenty years from June 1912 (0.6% a year), from September 1929 (0.4%) and from March 1962 (0.3%). "Never lost over 20 years" rests on a few episodes that ended just above the line. Ľuboš Pástor and Robert Stambaugh make the wider point in [Are Stocks Really Less Volatile in the Long Run?](https://doi.org/10.1111/j.1540-6261.2012.01722.x){:target="_blank"} (Journal of Finance, 2012): once the uncertainty about the expected return itself is counted, "stocks are substantially more volatile over long horizons from an investor's perspective", even with two centuries of data.

## What This Means for a Long-Horizon Allocation

Over 155 years of US data, the probability of losing money after inflation fell from 30.5% over one year to zero over 21 years and more, and shares beat bonds in 98.1% of twenty-year periods. On that record, time did diversify the chance of a loss.

I don't think that supports the stronger claim that shares become safe. The end amount got harder to predict, insurance against a shortfall got more expensive, and in the wider set of 16 markets about one in eight twenty-year periods lost money, with France below zero almost half the time. The US result also leans on reinvested dividends, low costs and seven separate twenty-year spans. For a pension fund, an insurer or a target-date glide path, my reading is that a long horizon does support holding shares, as long as the model also carries the smaller chance of a much larger loss.

The numbers to watch are the share of losing periods in your own market, measured on total return after costs and inflation, next to the spread of end wealth and the cost of a floor at the horizon you promise. All figures here are before taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the real total return price and real price of the S&P Composite index, the consumer price index and the long interest rate. The [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), yearly total returns on equity after inflation for 16 countries, 1871 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Shiller's prices are monthly averages of daily closes, and the real total return price reinvests dividends and is deflated with the consumer price index. The Macrohistory Database ends in 2020, so the comparison of 16 markets stops there. Its returns include dividends and are deflated with each country's consumer prices, in local currency.

**What I did to it:** the bond is a ten-year government bond bought at par at the long interest rate of each month, held for one month and sold at the next month's rate with 119 months left, then deflated with consumer prices. US holding periods start in every month and end in the same month k years later. For the 16 markets I used calendar-year windows and left out windows with a missing year (Japan's 1946 and 1947). The insurance cost is the Black-Scholes price of a put with a strike that grows at the risk-free rate, as in Bodie (1995), which reduces to a function of volatility and horizon only; the volatility is the standard deviation of one-year log returns of US shares, 18.1%.

**Limits:** overlapping periods make the shares of losing periods look more precise than they are, with seven separate twenty-year spans in the US data. Monthly averages smooth the one-year extremes. The 16 markets are correlated and start at different dates (1900 for Spain, Switzerland and the Netherlands). No taxes are taken off.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data. The same Shiller data tested [whether stock returns revert to the mean](/articles/stock-returns-mean-reversion) and [the equity risk premium since 1871](/articles/equity-risk-premium-history).

**Further reading:** Zvi Bodie, [On the Risk of Stocks in the Long Run](https://doi.org/10.2469/faj.v51.n3.1901){:target="_blank"} (Financial Analysts Journal, 1995). Ľuboš Pástor and Robert Stambaugh, [Are Stocks Really Less Volatile in the Long Run?](https://doi.org/10.1111/j.1540-6261.2012.01722.x){:target="_blank"} (Journal of Finance, 2012). Aizhan Anarkulova, Scott Cederburg and Michael O'Doherty, [Stocks for the Long Run? Evidence from a Broad Sample of Developed Markets](https://doi.org/10.1016/j.jfineco.2021.06.040){:target="_blank"} (Journal of Financial Economics, 2022).

{% include ft-charts-script.html %}
