---
title: "Gold and Stocks: Zero Correlation on Average Since 1971"
seo_title: "Gold and Stock Correlation: US Data From 1971 to 2025"
date: 2034-09-12 15:00:00 +0200
last_modified_at: 2034-09-12
permalink: /articles/gold-stock-correlation
excerpt: "Since 1971 the correlation of monthly gold and S&P 500 returns was zero, but over five-year spans it swung from -0.5 to +0.4, more than chance explains."
description: "What is the correlation between gold and stocks? From 1971 to 2025 it averaged zero for the S&P 500, swung from -0.5 to +0.4 over five years and differed by currency."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Gold is held because it moves on its own when shares move. Over half a century that held on average, but the figure a risk model puts in for it kept changing."
key_points:
  - "From September 1971 to December 2025 the correlation of monthly gold and S&P 500 returns was zero, which is what makes gold a hedge in the sense of Baur and Lucey."
  - "Over five-year spans the correlation ran from about -0.5 in the early 1990s to about +0.4 in the early 1980s, wider than chance alone would give."
  - "A tenth in gold lowered the risk of a share portfolio about as much as a tenth in cash. For a Japanese investor, with gold in yen, it moved somewhat with shares."
cover:
  image: /assets/images/articles/gold-stock-correlation/cover.jpg
  alt: "Wood engraving of a packed trading room in 1869, men in top hats shouting and raising their fists, more traders leaning over a balcony above and a chandelier hanging in the middle."
  credit: "Scene in the New York Gold room during the excitement of September 24th, 1869, Frank Leslie's Illustrated Newspaper, public domain (Library of Congress via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Scene_in_the_New_York_Gold_room_during_the_excitement_of_September_24th,_1869_LCCN2004667828.jpg"
  position: "50% 40%"
  creator: "Frank Leslie's Illustrated Newspaper"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In August 1990, the month Iraq invaded Kuwait, the S&P 500 lost about 8% and the price of gold rose by about 9%. In February 1991, when the Gulf War ended, it went the other way round: shares gained about 12% and gold lost about 5%.

How closely do gold and shares move together over longer stretches? On average they don't. From September 1971 to December 2025 the correlation of their monthly returns was zero. That is the main reason to hold gold next to shares, since an asset that moves on its own lowers the risk of a portfolio even when it doesn't rise in every fall. The average hides a lot of movement, though. Over five-year spans the correlation went from about -0.5 to about +0.4, and those swings were too large to be chance. I use the World Bank's monthly gold price and Robert Shiller's S&P 500 data with dividends from 1971 to 2025, and stock indices of the United Kingdom, Germany and Japan from 1996. What gold did in the bear markets themselves is in [what gold did in every stock market crash since 1971](/articles/gold-stock-market-crashes).

## Over Five Decades the Correlation Was Zero

Harry Markowitz showed in 1952 that the risk of a portfolio depends on how its assets move together, not only on how much each one moves.[^markowitz] Dirk Baur and Brian Lucey applied that to gold in 2010. They call gold a hedge for shares when it is "uncorrelated with stocks or bonds on average", and found it was one in the United States, the United Kingdom and Germany.[^bl]

Correlation measures how closely the returns of two assets move together, on a scale from -1 (always opposite) to +1 (always together), with zero meaning the direction of one says nothing about the other. Measured on monthly returns, the decades did not agree with each other:

{% capture code_decades %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)

# monthly total return of the S&P 500 and monthly change of the gold price
price, dividend = shiller["Price"], shiller["Dividend"]
returns = pd.DataFrame({"S&P 500": (price + dividend / 12) / price.shift(1) - 1, "Gold": gold.pct_change()})
returns = returns.loc["1971-09":"2025-12"].dropna()

decades = {"1970s": ("1971-09", "1979-12"), "1980s": ("1980", "1989"), "1990s": ("1990", "1999"),
           "2000s": ("2000", "2009"), "2010s": ("2010", "2019"), "2020 to 2025": ("2020", "2025"),
           "Whole period": ("1971-09", "2025-12")}
correlation = pd.Series({name: returns.loc[start:end].corr().iloc[0, 1] for name, (start, end) in decades.items()})
print(correlation.round(2))
```
{% endcapture %}
{% include ft-chart.html id="gsk-decades" src="/assets/data/article-charts.json" label="Correlation of monthly gold and S&P 500 returns by decade, September 1971 to December 2025" code=code_decades mcp="Using the World Bank monthly gold price and Robert Shiller's S&P 500 data (price plus dividends), what was the correlation of monthly gold and S&P 500 total returns in each decade from September 1971 to December 2025, and over the whole period?" %}

**Over the whole period the correlation was 0.00.** Gold passed Baur and Lucey's test on the full history, and it kept passing it after their paper came out: from 2010 to 2025 the correlation was zero as well. Within that, the 1980s and the years from 2020 leaned towards shares moving with gold, and the 1990s and 2010s towards the opposite.

## Five-Year Correlations Swung More Than Chance Explains

A risk model usually takes its correlations from the last few years of data, and over a few years at a time gold was far less steady:

{% capture code_rolling %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)

price, dividend = shiller["Price"], shiller["Dividend"]
returns = pd.DataFrame({"S&P 500": (price + dividend / 12) / price.shift(1) - 1, "Gold": gold.pct_change()})
returns = returns.loc["1971-09":"2025-12"].dropna()

# correlation over the previous 60 months
rolling = returns["S&P 500"].rolling(60).corr(returns["Gold"]).dropna()
print(rolling.describe().round(2))
print(rolling.idxmin(), rolling.idxmax())
```
{% endcapture %}
{% include ft-chart.html id="gsk-rolling" src="/assets/data/article-charts.json" label="Five-year rolling correlation of monthly gold and S&P 500 returns, August 1976 to December 2025" code=code_rolling mcp="Using the World Bank monthly gold price and Robert Shiller's S&P 500 data (price plus dividends), what was the rolling 60-month correlation of monthly gold and S&P 500 total returns from 1971 to December 2025, and when was it highest and lowest?" %}

**Over five years the correlation ran from -0.52 to +0.41.** Two assets with nothing to do with each other would still show some swings over five years, roughly between -0.27 and +0.26. Gold and shares went past that range a fifth of the time, and that is too often to be chance.

The high point came in the five years to early 1985. In October 1979 the Federal Reserve under Paul Volcker stopped steering the federal funds rate from day to day to bring inflation down, and interest rates swung far more after that.[^volcker] My reading is that shares and gold were then both reacting to the same news about rates, although the data shows the timing and not the cause. The low point, in the five years to August 1993, held the Gulf War months from the opening of this article, when gold and shares moved hard in opposite directions. Without August and September 1990 that window still has a correlation of -0.47, so it was not those two months alone.

This doesn't match the pattern of bonds. The correlation of shares and Treasuries was positive through the 1980s and 1990s and negative for most of the years after 2000 ([stock-bond correlation](/articles/stock-bond-correlation)), while gold's swings came at other times.

## Over Ten Years Gold and Shares Took Turns

Month by month the two had no link, but over a decade they did. When one had a good ten years, the other usually had a poor one:

{% capture code_turns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)

price, dividend = shiller["Price"], shiller["Dividend"]
returns = pd.DataFrame({"S&P 500": (price + dividend / 12) / price.shift(1) - 1, "Gold": gold.pct_change()})
returns = returns.loc["1971-09":"2025-12"].dropna()

# annualised return over the previous 120 months
ten_year = np.expm1(np.log1p(returns).rolling(120).sum() / 10).dropna()
print(ten_year.iloc[::12].round(3))
```
{% endcapture %}
{% include ft-chart.html id="gsk-turns" src="/assets/data/article-charts.json" label="Ten-year annualised return of gold and the S&P 500, August 1981 to December 2025" code=code_turns mcp="Using the World Bank monthly gold price and Robert Shiller's S&P 500 data (price plus dividends), what was the annualised return of gold and of the S&P 500 over every rolling ten-year window ending between August 1981 and December 2025?" %}

**Gold earned more over the ten years to the early 1980s and over those ending between 2007 and 2016; shares earned more in all the other windows.** Gold's good decades were the inflation of the 1970s and the years around the 2008 financial crisis, and those of shares were the boom of the 1980s and 1990s and the decade after the crisis. By December 2025 the two were level, both at close to 15% a year over the previous ten years.

This only holds over long spans, and 54 years hold no more than about five separate ten-year periods, so I would read it as a pattern of a few decades and nothing firmer.

## Gold Swung More Than Shares but Added Almost No Risk

Gold's price moved more than the S&P 500: its monthly returns were about a third more volatile. Volatility here is how far returns spread around their average. Even so, a portfolio that held a tenth in gold and nine tenths in the S&P 500 was less risky than shares alone, about as much as one with a tenth in cash would have been:

{% capture code_risk %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)

price, dividend = shiller["Price"], shiller["Dividend"]
returns = pd.DataFrame({"S&P 500": (price + dividend / 12) / price.shift(1) - 1, "Gold": gold.pct_change()})
returns = returns.loc["1971-09":"2025-12"].dropna()

# 90% S&P 500 and 10% gold, rebalanced every month, against the S&P 500 alone
mix = 0.9 * returns["S&P 500"] + 0.1 * returns["Gold"]
change_with_gold = (mix.rolling(60).std() / returns["S&P 500"].rolling(60).std() - 1).dropna()
change_with_cash = -0.1  # a tenth in riskless cash scales the volatility down by a tenth

print((returns.std() * 12 ** 0.5).round(3), round(mix.std() * 12 ** 0.5, 3))
print(change_with_gold.describe().round(3))
```
{% endcapture %}
{% include ft-chart.html id="gsk-risk" src="/assets/data/article-charts.json" label="Change in five-year volatility of a share portfolio with a tenth in gold or in cash, August 1976 to December 2025" code=code_risk mcp="Using the World Bank monthly gold price and Robert Shiller's S&P 500 data (price plus dividends), compare the rolling 60-month volatility of monthly returns of a portfolio of 90% S&P 500 and 10% gold, rebalanced monthly, with that of the S&P 500 alone, from 1971 to December 2025." %}

**A tenth in gold lowered risk in nine of every ten five-year spans, by about a tenth over the whole period.** That is what portfolio theory predicts. When two assets don't move together, the risk of the mix is lower than the average of their risks, and gold's own swings count for very little because they don't add to the swings of the shares. Over the whole period they made up about 2% of the mixed portfolio's risk, measured as variance.

That is also the limit of what gold did here. Cash lowered risk by about the same amount, so the case for gold rests on what it earned over the long run, which is a different question from its correlation and depended a lot on the 1970s ([gold as an inflation hedge](/articles/gold-inflation-hedge)).

## Where It Misleads: The Currency and the Early 1980s

The zero is a figure for an investor in dollars. In other markets, with gold priced in the local currency, the result over the same 30 years was not the same everywhere:

{% capture code_markets %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^FTSE", "^GDAXI", "^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", benchmark_ticker=None)

gold = {currency: economics.get_commodity_prices(commodity="Gold", currency=currency)["Gold"].astype(float)
        for currency in ["GBP", "EUR", "JPY", "USD"]}
shiller = economics.get_shiller_stock_market_data().astype(float)
close = toolkit.get_historical_data()["Close"]

# monthly averages of the daily index closes, to match the monthly average gold price
close.index = pd.to_datetime(close.index.astype(str))
monthly = close.sort_index().resample("ME").mean()
monthly.index = monthly.index.to_period("M")
spx = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1) - 1

pairs = {"United States": (spx, gold["USD"]), "United Kingdom": (monthly["^FTSE"].pct_change(), gold["GBP"]),
         "Germany": (monthly["^GDAXI"].pct_change(), gold["EUR"]), "Japan": (monthly["^N225"].pct_change(), gold["JPY"]),
         "Japan, gold in dollars": (monthly["^N225"].pct_change(), gold["USD"])}
correlation = {}
for name, (stocks, metal) in pairs.items():
    both = pd.DataFrame({"stocks": stocks, "gold": metal.pct_change()}).loc["1996-05":"2025-12"].dropna()
    correlation[name] = both.corr().iloc[0, 1]
print(pd.Series(correlation).round(2))
```
{% endcapture %}
{% include ft-chart.html id="gsk-markets" src="/assets/data/article-charts.json" label="Correlation of monthly gold and stock market returns in the United States, United Kingdom, Germany and Japan, May 1996 to December 2025" code=code_markets mcp="What was the correlation of monthly returns from May 1996 to December 2025 between the S&P 500 (Shiller, with dividends) and gold in dollars, the FTSE 100 and gold in pounds, the DAX and gold in euros, and the Nikkei 225 and gold in yen and in dollars, using monthly averages of daily index closes and the World Bank monthly gold price?" %}

**For a Japanese investor, gold in yen had a correlation of 0.14 with Japanese shares.** In dollars the same gold had a correlation of -0.08 with the Nikkei. The difference comes from the yen, which tended to rise against the dollar in the months Japanese shares fell, and that pulled down the price of gold in yen in exactly those months. So a gold position in a Japanese portfolio hedged less than the same position in a US one. Next to that, it shows that a correlation belongs to a currency as well as to two assets.

The second trap is time. In the five years to July 1981 a tenth in gold made a share portfolio more risky, by about 3%, and the same happened in every five-year window ending between 1981 and 1984. Gold's volatility was then about three times that of shares and the correlation was about +0.3. With the same volatility and no correlation, the tenth in gold would still have lowered risk by about 5%. So the cause was the correlation: gold's large swings after its 1980 peak came in the same direction as those of shares.

The headline figure itself is steady. Leaving out the 1970s, the correlation from 1980 was 0.02. Measured on month-end prices from 2006 instead of monthly averages it was 0.08, and on daily returns 0.04.

## What This Means for a Correlation Assumption

The textbook claim holds in this data: an asset with a low correlation lowers the risk of a portfolio, and gold did that for a US share portfolio in nine of ten five-year spans since 1976. Zero is a fair central figure for gold against US shares over long periods, and it stayed zero in the years after Baur and Lucey's paper. What the test does not show is that gold rises when shares fall. Zero means its direction gave no information either way.

For a risk model I would use zero as the central input and test the portfolio at -0.5 and +0.4 as well, the extremes of the five-year windows since 1976. The positive case matters most, because that is when gold stops lowering risk. Next to that, the correlation should be measured in the investor's own currency. The series to watch is the five-year correlation itself: when it stays above the chance range of about +0.26 for long, gold is behaving like part of the share portfolio, as it did in the early 1980s.

[^markowitz]: [Harry Markowitz, Portfolio Selection, Journal of Finance (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"}
[^bl]: [Dirk G. Baur and Brian M. Lucey, Is Gold a Hedge or a Safe Haven? An Analysis of Stocks, Bonds and Gold, The Financial Review (2010)](https://doi.org/10.1111/j.1540-6288.2010.00244.x){:target="_blank"}
[^volcker]: [Federal Reserve History, Volcker's Announcement of Anti-Inflation Measures](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"}

### Data and method

**Source:** the World Bank's [Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}, monthly average gold price in US dollars per troy ounce and converted into pounds, euros and yen; Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly S&P 500 price and dividends; daily closes of the FTSE 100, DAX and Nikkei 225 via FinancialModelingPrep. September 1971 to December 2025 for the United States, May 1996 to December 2025 for the comparison of countries.

**How the series is built:** the S&P 500 return is Shiller's monthly price plus a twelfth of the yearly dividend, over the previous month's price. Gold is the change in the monthly average price. The FTSE 100 and the Nikkei 225 are price indices and the DAX includes dividends; each is the average of its daily closes in the month, to match the monthly average gold price.

**What I did to it:** correlations are Pearson correlations of monthly returns, over a decade, the whole period or the previous 60 months. The chance range of -0.27 to +0.26 is the 2.5th to 97.5th percentile of five-year correlations when the gold series is shifted in a circle against the S&P 500 by 60 months or more, which keeps the patterns of each series but breaks the link between them; only 0.2% of the shifted series swung as widely as the real one. Ten-year returns are annualised over the previous 120 months. The mixed portfolio holds 90% S&P 500 and 10% gold, rebalanced every month, before costs and taxes; cash is taken as riskless.

**Limits:** monthly averages smooth both series, which understates volatility (so the text gives changes, not levels) and can move a correlation a little: month-end closes from October 2006 give 0.08 instead of -0.02. Ten-year windows overlap heavily. The country comparison starts in 1996 and uses price indices for the United Kingdom and Japan.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the World Bank gold price, Shiller's data and the index prices ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Dirk Baur and Brian Lucey, [Is Gold a Hedge or a Safe Haven? An Analysis of Stocks, Bonds and Gold](https://doi.org/10.1111/j.1540-6288.2010.00244.x){:target="_blank"} (The Financial Review, 2010), on the constant and time-varying link between gold, stocks and bonds. Claude Erb and Campbell Harvey, [The Golden Dilemma](https://econpapers.repec.org/RePEc:nbr:nberwo:18706){:target="_blank"} (NBER Working Paper 18706, 2013). Harry Markowitz, [Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x){:target="_blank"} (Journal of Finance, 1952).

{% include ft-charts-script.html %}
