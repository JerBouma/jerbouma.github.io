---
title: "Inflation Hedges Compared: Commodities Beat Every Surge"
seo_title: "The Best Inflation Hedge? Five Assets Tested, 1972 to 2025"
date: 2038-03-16 15:00:00 +0100
last_modified_at: 2038-03-16
permalink: /articles/inflation-hedges-compared
excerpt: "In five US inflation surges from 1972 to 2025 only a broad commodity basket beat inflation every time, gaining about 20% a year after inflation while US shares lost about 9%. Over 20-year spans shares, bonds and REITs always beat inflation and gold did not."
description: "Inflation hedges compared, 1972 to 2025: commodities beat inflation in all five US surges, gold in three, while stocks and TIPS lost. Over 20 years stocks always won."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Gold, commodities, TIPS, property and shares are each sold as protection against inflation. I wanted to see which of them kept up when US inflation took off, and which kept up over the long run."
key_points:
  - "In five US inflation surges from 1972 to 2025 a broad commodity basket gained about 20% a year after inflation and gold about 18%, while US shares lost about 9% a year."
  - "From February 2021 to the inflation peak of June 2022 a TIPS fund lost 2.5% while consumer prices rose 13%, because real yields climbed from below zero."
  - "Over every 20-year span from 1972 to 2025 shares, bonds and REITs beat inflation, against about three in five spans for gold, and a commodity fund lost about 6% a year after inflation from 2006 to 2025."
cover:
  image: /assets/images/articles/inflation-hedges-compared/cover.jpg
  alt: "Painting of a summer landscape with peasants raking and carrying hay in the foreground, women walking with baskets of fruit and vegetables on their heads, a village and a river valley in the distance."
  credit: "Haymaking, Pieter Bruegel the Elder, 1565, Lobkowicz Collections, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_haymaking,_by_Pieter_Bruegel_(I).jpg"
  position: "50% 55%"
  creator: "Pieter Bruegel the Elder"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From the summer of 1972 to the end of 1974, while the OPEC oil embargo quadrupled the price of oil, US consumer prices rose by about a quarter. Over those two and a half years US shares lost about half of their value after inflation, and a broad basket of commodities more than doubled.

So which asset protects a portfolio when inflation takes off? In the five US inflation surges from 1972 to 2025 only the commodity basket beat inflation every time, by about a fifth a year on average. Gold did so in three of the five. Shares, bonds and listed property lost value after inflation in most of them, and a fund of inflation-protected Treasuries lost in the surge of 2021 and 2022. Over 20 years the order turns around: shares, bonds and REITs beat inflation in every span, gold in about three in five.

This matters for anyone who sets an allocation with inflation in mind, because the asset that held up while inflation jumped was a different one from the asset that kept up over a working life. I use Kenneth French's US stock market returns, Robert Shiller's bond yields and consumer prices, the World Bank's prices of gold and 21 other commodities, Nareit's index of US equity REITs and the prices of a TIPS fund, from 1972 to 2025. The test covers a US investor in dollars. [Shares](/articles/stocks-during-inflation), [gold](/articles/gold-inflation-hedge) and [commodities](/articles/commodities-long-term-returns) each have an article of their own on inflation.

## Commodities Gained in the Surges, Shares and Bonds Lost

The test follows Henry Neville, Teun Draaisma, Ben Funnell, Campbell Harvey and Otto Van Hemert, who looked at a century of US, UK and Japanese data in [The Best Strategies for Inflationary Times](https://people.duke.edu/~charvey/Research/Published_Papers/P154_The_best_strategies.pdf){:target="_blank"} (2021). They define a surge as a period in which inflation over 12 months rises from around 2% to a peak of 5% or more, and found that "neither equities nor bonds perform well in real terms" in them. Of commodities they wrote that "they have a perfect track record of generating positive real returns" in the eight US surges since 1926.

Why would commodities do so well? Because they are part of what the price index measures, so when oil or food drive inflation, their prices are the inflation. A bond pays a fixed amount, so its price falls when yields rise with inflation. Shares are a claim on profits, which should keep pace with prices in the long run, but in a surge costs often rise first and investors pay less for each dollar of profit. Gold pays nothing and is held as a store of value, and REITs own buildings whose rents can go up, though often only when a lease is renewed.

Since 1972 there were five such surges, which together take up 141 of the 648 months. In those months the order was almost the reverse of the order in calmer times:

{% capture code_surges %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US consumer prices and ten-year bond yields from Robert Shiller, gold and 21 other commodity prices from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
prices = economics.get_commodity_prices(rounding=None).astype(float)
shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

# US equity REITs from Nareit
reits = economics.get_reit_index_returns(indices="All Equity REITs", period="monthly")
reits.index = reits.index.astype(str)

# US stock market and Treasury bill returns from Kenneth French
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
factors.index = factors.index.astype(str)

# the 22 commodities with futures contracts that the World Bank prices in every month since 1960
basket = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]


def equal_weights_every_december(prices):
    """The value of a basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({
    "Shares": factors["Mkt-RF"] + factors["RF"],
    "Bonds": bonds,
    "Gold": prices["Gold"].pct_change(),
    # commodity prices plus the interest on the cash behind a futures position, before the roll
    "Commodities": equal_weights_every_december(prices.loc["1971-12":"2025-12", basket]).pct_change() + factors["RF"],
    "REITs": reits["All Equity REITs"],
}).loc["1972-01":"2025-12"]
inflation = cpi.pct_change().loc[returns.index]
real = (1 + returns).div(1 + inflation, axis=0) - 1

# the US inflation surges since 1972 of Neville, Draaisma, Funnell, Harvey and Van Hemert (2021), and the one after their data ends
surges = {
    "1972 to 1974": ("1972-07", "1974-12"),
    "1977 to 1980": ("1977-02", "1980-03"),
    "1987 to 1990": ("1987-02", "1990-11"),
    "2007 to 2008": ("2007-09", "2008-07"),
    "2021 to 2022": ("2021-03", "2022-06"),
}
in_surge = pd.Series(False, index=real.index)
for start, end in surges.values():
    in_surge.loc[start:end] = True


def per_year(r):
    r = r.dropna()
    return (1 + r).prod() ** (12 / len(r)) - 1

table = pd.DataFrame({"In the five surges": real[in_surge].apply(per_year), "In all other months": real[~in_surge].apply(per_year)})

# calendar years with inflation above 5% from December to December
yearly = (1 + returns).groupby(returns.index.str[:4]).prod() - 1
yearly_inflation = (1 + inflation).groupby(inflation.index.str[:4]).prod() - 1
yearly_real = (1 + yearly).div(1 + yearly_inflation, axis=0) - 1
high = yearly_inflation > 0.05
calendar = pd.DataFrame({
    "Years above 5%": (1 + yearly_real[high]).prod() ** (1 / high.sum()) - 1,
    "Other years": (1 + yearly_real[~high]).prod() ** (1 / (~high).sum()) - 1,
})
```
{% endcapture %}
{% include ft-chart.html id="ihc-surges" src="/assets/data/article-charts.json" label="Return per year after US inflation of US shares, bonds, gold, a commodity basket and REITs in five inflation surges and in all other months, January 1972 to December 2025" code=code_surges mcp="Using Kenneth French's US market and risk-free returns, Robert Shiller's US stock market data, the World Bank commodity prices of gold, crude oil, copper and maize and Nareit's All Equity REITs index, what were the returns after inflation of US shares, ten-year bonds, gold, these commodities and US equity REITs from July 1972 to December 1974 and from March 2021 to June 2022?" %}

**In the five surges the commodity basket earned about 20% a year after inflation and gold about 18%, while US shares lost about 9% a year.** Bonds and REITs lost too. In all other months it was the other way round: shares earned about 12% a year after inflation and gold about 1.5%. An inflation hedge pays in the few years when the rest of the portfolio loses, and earns little in the many years between.

Splitting the data by calendar year instead, with the 11 years in which prices rose more than 5%, gives the same order: commodities and gold ahead of inflation, shares, bonds and REITs behind it.

## The Basket Kept Up in All Five Surges, Gold in Three

Each surge had its own story, though most of them came with a jump in the oil price. The second came with the Iranian revolution of 1979, which set off the second oil shock. The third ended in 1990, when Iraq's invasion of Kuwait sent the oil price up, the fourth ended in July 2008, the month the oil price reached its record, and the fifth followed the pandemic and Russia's invasion of Ukraine in February 2022. The basket rose after inflation in each of them:

{% capture code_each %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US consumer prices and ten-year bond yields from Robert Shiller, gold and 21 other commodity prices from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
prices = economics.get_commodity_prices(rounding=None).astype(float)
shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

# US equity REITs from Nareit
reits = economics.get_reit_index_returns(indices="All Equity REITs", period="monthly")
reits.index = reits.index.astype(str)

# US stock market and Treasury bill returns from Kenneth French
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
factors.index = factors.index.astype(str)

# the 22 commodities with futures contracts that the World Bank prices in every month since 1960
basket = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]


def equal_weights_every_december(prices):
    """The value of a basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({
    "Shares": factors["Mkt-RF"] + factors["RF"],
    "Bonds": bonds,
    "Gold": prices["Gold"].pct_change(),
    # commodity prices plus the interest on the cash behind a futures position, before the roll
    "Commodities": equal_weights_every_december(prices.loc["1971-12":"2025-12", basket]).pct_change() + factors["RF"],
    "REITs": reits["All Equity REITs"],
}).loc["1972-01":"2025-12"]
inflation = cpi.pct_change().loc[returns.index]
real = (1 + returns).div(1 + inflation, axis=0) - 1

# the US inflation surges since 1972 of Neville, Draaisma, Funnell, Harvey and Van Hemert (2021), and the one after their data ends
surges = {
    "1972 to 1974": ("1972-07", "1974-12"),
    "1977 to 1980": ("1977-02", "1980-03"),
    "1987 to 1990": ("1987-02", "1990-11"),
    "2007 to 2008": ("2007-09", "2008-07"),
    "2021 to 2022": ("2021-03", "2022-06"),
}
in_surge = pd.Series(False, index=real.index)
for start, end in surges.values():
    in_surge.loc[start:end] = True


def per_year(r):
    r = r.dropna()
    return (1 + r).prod() ** (12 / len(r)) - 1

# TIPS: the iShares TIPS Bond ETF, from December 2003
tips = Toolkit(["TIP"], start_date="2003-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
tip = tips.get_historical_data(period="daily")["Adj Close"]
tip.index = tip.index.astype(str)
real["TIPS"] = (1 + tip.groupby(tip.index.str[:7]).last().pct_change()).reindex(real.index) / (1 + inflation) - 1

# the total return after inflation over each surge
each = pd.DataFrame({name: (1 + real.loc[start:end]).prod(min_count=1) - 1 for name, (start, end) in surges.items()})
each.loc["TIPS", ["1972 to 1974", "1977 to 1980", "1987 to 1990"]] = None
prices_rose = {name: (1 + inflation.loc[start:end]).prod() - 1 for name, (start, end) in surges.items()}
```
{% endcapture %}
{% include ft-chart.html id="ihc-each" src="/assets/data/article-charts.json" label="Total return after US inflation of US shares, bonds, gold, a commodity basket, REITs and TIPS in each of five inflation surges, 1972 to 2022" code=code_each mcp="Using Kenneth French's US market returns, Robert Shiller's consumer price index, the World Bank gold price, Nareit's All Equity REITs index and the TIP fund, what were the total returns after US inflation of US shares, gold, US equity REITs and TIP from September 2007 to July 2008 and from March 2021 to June 2022?" %}

**The commodity basket beat inflation in all five surges, gold in three, and US shares only in the surge of 1987 to 1990, by about 4%.** Gold's record rests on the 1970s. Both of its large gains came in the decade after August 1971, when the United States ended the dollar's link to gold and its price was free to catch up. In the surge of 1987 to 1990 gold lost about a fifth after inflation, and in 2021 and 2022 about a tenth. REITs beat inflation only in the surge of 1977 to 1980.

The last surge is a test the authors couldn't run, because their data ends in April 2021. It came out the same way: from March 2021 to June 2022 the basket gained about 15% after inflation and shares lost about 16%.

## TIPS Paid Inflation but Lost on Rising Real Yields

Treasury Inflation-Protected Securities are the textbook hedge, and for a good reason. Their principal rises with consumer prices, so a TIPS bond held to maturity pays inflation plus the real yield that was fixed when it was bought. Neville and co-authors found that TIPS, rebuilt back to 1959, earned about 2% a year after inflation in the five most recent surges of their sample. They also warned in 2021 that a real yield of -0.9% made TIPS "a very expensive inflation hedge going forward."

A fund doesn't hold its bonds to maturity. It keeps its maturity about the same, so its price moves with the real yield, the return above inflation that a new TIPS bond pays. In early 2021 that yield was below zero, and it rose above zero within the surge:

{% capture code_tips %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome, Toolkit

# a fund of TIPS and a fund of seven- to ten-year nominal Treasuries, at the end of each month
toolkit = Toolkit(["TIP", "IEF"], start_date="2021-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
daily = toolkit.get_historical_data(period="daily")["Adj Close"]
daily.index = daily.index.astype(str)
funds = daily.groupby(daily.index.str[:7]).last().loc["2021-02":"2025-12"]

# US consumer prices from Robert Shiller
economics = Economics(start_date="2021-01-01", end_date="2025-12-31")
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
shiller.index = shiller.index.astype(str)
cpi = shiller["Consumer Price Index"].loc["2021-02":"2025-12"]

values = pd.concat([funds / funds.iloc[0] * 100, (cpi / cpi.iloc[0] * 100).rename("Consumer prices")], axis=1)

# the ten-year real yield of the Federal Reserve's TIPS curve
fixed_income = FixedIncome(start_date="2004-01-01", end_date="2025-12-31")
real_yield = fixed_income.get_federal_reserve_yield_curve(curve="real", period="monthly")["10Y"]
```
{% endcapture %}
{% include ft-chart.html id="ihc-tips" src="/assets/data/article-charts.json" label="Total return of a TIPS fund and a nominal Treasury fund against US consumer prices from February 2021 to December 2025, and the ten-year TIPS real yield from 2004 to 2025" code=code_tips mcp="What were the monthly total returns of the TIP and IEF funds from February 2021 to December 2025, and the ten-year real yield of the Federal Reserve's TIPS yield curve at the end of every month from 2004 to 2025?" %}

**From February 2021 to the peak of inflation in June 2022 the TIPS fund lost 2.5% while consumer prices rose 13%.** The fund of nominal Treasuries lost about 10% over the same months, so TIPS did protect against the inflation itself. What they lost came from the real yield, which went from about -0.7% to about 0.7%. In the surge of 2007 to 2008, which started with a real yield of 2.4%, the same fund beat inflation by about 5%.

So TIPS protect against inflation, but a fund of them doesn't protect against a rise in real yields, and in 2022 both came together. At the end of 2025 the ten-year real yield was about 2%, a little below where it was when the surge of 2007 began.

## Over 20 Years Shares, Bonds and REITs Always Beat Inflation

The textbook view of shares as a long-run inflation hedge is about longer horizons than a surge. Companies can raise their prices, and over the years their profits and dividends grow with inflation. Over long spans the surges were outweighed by the years in between:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US consumer prices and ten-year bond yields from Robert Shiller, gold and 21 other commodity prices from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
prices = economics.get_commodity_prices(rounding=None).astype(float)
shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

# US equity REITs from Nareit
reits = economics.get_reit_index_returns(indices="All Equity REITs", period="monthly")
reits.index = reits.index.astype(str)

# US stock market and Treasury bill returns from Kenneth French
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
factors.index = factors.index.astype(str)

# the 22 commodities with futures contracts that the World Bank prices in every month since 1960
basket = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]


def equal_weights_every_december(prices):
    """The value of a basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({
    "Shares": factors["Mkt-RF"] + factors["RF"],
    "Bonds": bonds,
    "Gold": prices["Gold"].pct_change(),
    # commodity prices plus the interest on the cash behind a futures position, before the roll
    "Commodities": equal_weights_every_december(prices.loc["1971-12":"2025-12", basket]).pct_change() + factors["RF"],
    "REITs": reits["All Equity REITs"],
}).loc["1972-01":"2025-12"]
inflation = cpi.pct_change().loc[returns.index]
real = (1 + returns).div(1 + inflation, axis=0) - 1

# the US inflation surges since 1972 of Neville, Draaisma, Funnell, Harvey and Van Hemert (2021), and the one after their data ends
surges = {
    "1972 to 1974": ("1972-07", "1974-12"),
    "1977 to 1980": ("1977-02", "1980-03"),
    "1987 to 1990": ("1987-02", "1990-11"),
    "2007 to 2008": ("2007-09", "2008-07"),
    "2021 to 2022": ("2021-03", "2022-06"),
}
in_surge = pd.Series(False, index=real.index)
for start, end in surges.values():
    in_surge.loc[start:end] = True


def per_year(r):
    r = r.dropna()
    return (1 + r).prod() ** (12 / len(r)) - 1

# the return per year after inflation over every 10- and 20-year span
spans = {}
for years in (10, 20):
    rolling = (1 + real).rolling(12 * years).apply(lambda r: r.prod(), raw=True) ** (1 / years) - 1
    spans[f"{years} years"] = (rolling.dropna() > 0).mean()
spans = pd.DataFrame(spans)
```
{% endcapture %}
{% include ft-chart.html id="ihc-long" src="/assets/data/article-charts.json" label="Share of rolling 10- and 20-year spans in which US shares, bonds, gold, a commodity basket and REITs beat US inflation, 1972 to 2025" code=code_long mcp="Using Kenneth French's US market returns, Robert Shiller's US stock market data, the World Bank gold price and Nareit's All Equity REITs index, what was the return per year after inflation of US shares, ten-year bonds, gold and US equity REITs over every 20-year span from 1972 to 2025?" %}

**In every 20-year span from 1972 to 2025 shares, bonds, REITs and the commodity basket beat inflation, against about three in five spans for gold.** Over ten years shares beat inflation in about nine of ten spans and REITs in all of them, while gold did so in just over half. Over the whole period shares earned about 7% a year after inflation and gold about 5%.

These spans overlap, so 54 years hold only two or three 20-year periods that don't share a month. The result is in line with the long history of US shares, though, which shows the same pattern [over 150 years](/articles/stocks-during-inflation): a sharp loss in a surge, made back over the following decades.

## Where It Misleads: The Surges Are Dated Afterwards

The surges are known only with hindsight. Their start is clear soon enough, but nobody knows where the peak is until inflation has come down again, and much of the gain came early. A more honest test is an investor who buys when inflation over 12 months first reaches 5% and holds for a year. That happened four times since 1972, and the late buyer got far less:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# US consumer prices and ten-year bond yields from Robert Shiller, gold and 21 other commodity prices from the World Bank
shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float)
prices = economics.get_commodity_prices(rounding=None).astype(float)
shiller.index, prices.index = shiller.index.astype(str), prices.index.astype(str)

# US equity REITs from Nareit
reits = economics.get_reit_index_returns(indices="All Equity REITs", period="monthly")
reits.index = reits.index.astype(str)

# US stock market and Treasury bill returns from Kenneth French
toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1971-01-01", end_date="2025-12-31", benchmark_ticker=None)
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly")
factors.index = factors.index.astype(str)

# the 22 commodities with futures contracts that the World Bank prices in every month since 1960
basket = [
    "Crude oil average", "Natural gas US", "Cocoa", "Coffee Arabica", "Soybeans", "Soybean oil", "Soybean meal", "Maize",
    "Wheat US HRW", "Sugar world", "Cotton A Index", "Orange", "Beef", "Aluminum", "Copper", "Lead", "Tin", "Nickel",
    "Zinc", "Gold", "Platinum", "Silver",
]


def equal_weights_every_december(prices):
    """The value of a basket that goes back to equal weights every December."""
    dates = [prices.index[0]] + [m for m in prices.index if m.endswith("-12")]
    value, out = 1.0, {prices.index[0]: 1.0}
    for a, b in zip(dates[:-1], dates[1:]):
        year = (prices.loc[a:b] / prices.loc[a]).mean(axis=1) * value
        out.update(year.to_dict())
        value = year.iloc[-1]
    return pd.Series(out)


cpi, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]

# a ten-year bond bought at par every month and sold a month later at the new yield
before = rate.shift(1)
discount = (1 + rate / 12) ** -119
bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1

returns = pd.DataFrame({
    "Shares": factors["Mkt-RF"] + factors["RF"],
    "Bonds": bonds,
    "Gold": prices["Gold"].pct_change(),
    # commodity prices plus the interest on the cash behind a futures position, before the roll
    "Commodities": equal_weights_every_december(prices.loc["1971-12":"2025-12", basket]).pct_change() + factors["RF"],
    "REITs": reits["All Equity REITs"],
}).loc["1972-01":"2025-12"]
inflation = cpi.pct_change().loc[returns.index]
real = (1 + returns).div(1 + inflation, axis=0) - 1

# the US inflation surges since 1972 of Neville, Draaisma, Funnell, Harvey and Van Hemert (2021), and the one after their data ends
surges = {
    "1972 to 1974": ("1972-07", "1974-12"),
    "1977 to 1980": ("1977-02", "1980-03"),
    "1987 to 1990": ("1987-02", "1990-11"),
    "2007 to 2008": ("2007-09", "2008-07"),
    "2021 to 2022": ("2021-03", "2022-06"),
}
in_surge = pd.Series(False, index=real.index)
for start, end in surges.values():
    in_surge.loc[start:end] = True


def per_year(r):
    r = r.dropna()
    return (1 + r).prod() ** (12 / len(r)) - 1

# a late buyer: the 12 months after inflation over 12 months first reached 5%, after at least a year below it
yoy = cpi.pct_change(12).loc[real.index]
late = pd.Series(False, index=real.index)
below = 0
for i, (month, value) in enumerate(yoy.items()):
    if value >= 0.05 and below >= 12:
        late.iloc[i + 1:i + 13] = True
    below = below + 1 if value < 0.05 else 0
buying_late = pd.DataFrame({"After inflation reached 5%": real[late].apply(per_year), "In the five surges": real[in_surge].apply(per_year)})

# a commodity fund that pays the roll and a fee: GSG, from August 2006
fund = Toolkit(["GSG"], start_date="2006-07-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
gsg = fund.get_historical_data(period="daily")["Adj Close"]
gsg.index = gsg.index.astype(str)
gsg = (1 + gsg.groupby(gsg.index.str[:7]).last().pct_change().loc["2006-08":]) / (1 + inflation.loc["2006-08":]) - 1
since = pd.DataFrame({"GSG fund": gsg, "Commodity basket": real.loc["2006-08":, "Commodities"]})
fund_table = pd.DataFrame({
    "In the two surges": since[in_surge.loc["2006-08":]].apply(per_year),
    "In all other months": since[~in_surge.loc["2006-08":]].apply(per_year),
    "All months": since.apply(per_year),
})
```
{% endcapture %}
{% include ft-chart.html id="ihc-checks" src="/assets/data/article-charts.json" label="Returns after US inflation for a buyer who waited until inflation reached 5%, and of the commodity fund GSG against the commodity basket, 2006 to 2025" code=code_checks mcp="Using the World Bank commodity prices, Robert Shiller's consumer price index and the GSG fund, what were the returns after US inflation of crude oil, copper, maize, gold and GSG from July 2021 to June 2022 and in every year from 2006 to 2025?" %}

**For the late buyer the commodity basket earned about 9% a year after inflation, less than half of its 20% in the surges themselves.** Gold held up better, at about 12%, and shares lost about 17%. In 2008 the basket fell with everything else in the financial crisis that followed the oil peak.

The basket also isn't something an investor could buy. It holds prices plus bill interest, and leaves out the cost of rolling futures that a commodity fund pays. The second tab shows GSG, a large US fund that follows the S&P GSCI. From 2006 to 2025 it gained about 38% a year after inflation in the two surges, more than the basket. In all other months it lost about 11% a year, so over the whole period it lost about 6% a year after inflation, while the basket gained about 5%. Why the roll cost so much is in [the article on commodity returns](/articles/commodities-long-term-returns).

Five surges are also few, and most came with a jump in the oil price. A surge with another cause, such as wages or rents, could rank the assets differently.

## What This Means for an Inflation Hedge

The textbook view holds in these data, but the timing matters. Over 20 years shares, bonds and REITs all beat US inflation from 1972 to 2025, and shares did so by the most. In the surges themselves, the months a hedge is bought for, only commodities kept up every time, gold kept up in three of five, and shares and bonds lost together.

So the first question for a professional is which risk the hedge is for. A pension fund with liabilities linked to prices, or a portfolio that has to pay out within a few years, is exposed to the surge itself, and there commodities did the job at a cost in every other year. For a long horizon the protection came from owning real businesses and from the years between the surges. For TIPS, I would look at the real yield when they are bought and at whether the bonds are held to maturity, because that decides whether they protect against inflation alone or also carry the risk of higher real yields.

What I would watch is inflation over 12 months crossing about 2% and still rising, since that is where every surge in these data started, and what the hedge costs while nothing happens: the roll of a commodity fund, or a real yield below zero for TIPS.

### Data and method

**Source:** monthly US stock market and one-month Treasury bill returns from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}; ten-year US government bond yields and the US consumer price index from [Robert Shiller's US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}; monthly prices of gold and 21 other commodities from the World Bank's [Commodity Price Data (The Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}; the FTSE Nareit All Equity REITs index from [Nareit](https://www.reit.com/data-research/reit-indexes/monthly-index-values-returns){:target="_blank"}; the Federal Reserve's TIPS yield curve; and daily prices of the TIP, IEF and GSG funds from Yahoo Finance. January 1972 to December 2025, the funds from their first full month (TIP December 2003, GSG August 2006).

**How the series is built:** shares are the US stock market with dividends reinvested. Bonds are a ten-year US government bond bought at par every month at last month's yield and sold a month later at the new yield. The commodity basket holds 22 World Bank prices in equal amounts and goes back to equal weights every December, plus the bill rate: the same 22 prices as in the article on commodities in a portfolio. REITs are the All Equity REITs index with dividends. Fund prices include distributions and are after fees.

**What I did to it:** every return is after US consumer price inflation. The five surges are the US periods of Neville and co-authors since 1972, with their dates, and the surge of March 2021 to June 2022 dated with their rule, which starts a surge when inflation over 12 months rises past 2% and ends it at a peak of 5% or more. Pooled returns are per year over all surge months together. The late buyer holds for the 12 months after the first month with inflation of 5% or more after at least a year below it (April 1973, April 1989, June 2008 and June 2021). Rolling spans start at every month-end.

**Limits:** the World Bank prices and Shiller's bond yields are monthly averages, while the stock, REIT and fund returns are month-end values, which smooths the swings of the basket and the bonds a little. The basket leaves out the roll of futures, and every return except the funds' is before costs and taxes. Five surges is a small sample, most of them with a jump in the oil price. TIPS only exist as a fund from December 2003, so they are in the last two surges only. The data covers one investor in dollars.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the [Shiller data](/projects/financetoolkit/docs/economics/shiller-stock-market-data), the [World Bank commodity prices](/projects/financetoolkit/docs/economics/commodity-prices) and the Fama-French factors used here. The Python button on each chart shows the code that rebuilds it, and the MCP button a question that fetches the main series behind it.

**Further reading:** Henry Neville, Teun Draaisma, Ben Funnell, Campbell R. Harvey and Otto Van Hemert, [The Best Strategies for Inflationary Times](https://people.duke.edu/~charvey/Research/Published_Papers/P154_The_best_strategies.pdf){:target="_blank"} (Journal of Portfolio Management, 2021). Eugene Fama and G. William Schwert, [Asset Returns and Inflation](https://ideas.repec.org/a/eee/jfinec/v5y1977i2p115-146.html){:target="_blank"} (Journal of Financial Economics, 1977). Claude Erb and Campbell Harvey, [The Golden Dilemma](https://people.duke.edu/~charvey/Research/Published_Papers/P113_The_golden_dilemma.pdf){:target="_blank"} (Financial Analysts Journal, 2013).

{% include ft-charts-script.html %}
