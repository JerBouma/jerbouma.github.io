---
title: "Do the Australian and Canadian Dollars Follow Commodities?"
seo_title: "Commodity Currencies Tested on Monthly Data, 1984 to 2025"
date: 2039-03-01 15:00:00 +0100
last_modified_at: 2039-03-01
permalink: /articles/commodity-currencies
excerpt: "From 1984 to 2025, a 10% rise in commodity prices came with a rise of about 4% in the Australian dollar in the same month. Last month's commodity prices said nothing about next month's currency."
description: "Commodity currencies tested, 1984 to 2025: the Australian and Canadian dollars rose with commodity prices in the same month, but last month's prices did not forecast them."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Australia and Canada sell the world coal, metals, grain and oil, so their currencies are said to rise and fall with commodity prices. Forty-two years of monthly data show how close that link was, how much of it was simply the US dollar, and whether it helps to forecast anything."
key_points:
  - "In the fifth of months in which commodity prices rose most, the Australian dollar gained 1.7% against the US dollar on average, twice as much as the euro, and it lost 2.1% in the fifth in which they fell most."
  - "Part of the link is the US dollar itself, which tends to fall when commodity prices rise. After taking that and the stock market out, about three quarters of the link remained for the Australian and Canadian dollars, against a third for the euro."
  - "Last month's commodity prices called the next month's direction of both currencies right in half of the months from 2000 to 2025, no better than a coin toss."
cover:
  image: /assets/images/articles/commodity-currencies/cover.jpg
  alt: "A painting of a wooden shearing shed in which men bend over sheep and clip their wool, with a boy carrying a fleece on the left and an old man watching on the right."
  credit: "Tom Roberts, Shearing the Rams, 1890, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Tom_Roberts_-_Shearing_the_rams_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Tom Roberts"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In April 2001 the Australian dollar bought about 50 US cents. Ten years later, at the height of the mining boom that China's demand for iron ore and coal had set off, it bought $1.08, and it had risen above the US dollar for the first time since it was floated at the end of 1983. Over the same years the prices of the world's main commodities more than doubled after inflation.

Do the currencies of commodity exporters follow commodity prices? Month by month, they did. From 1984 to 2025, a 10% rise in a broad basket of commodity prices came with a rise of about 4% in the Australian dollar and 2% in the Canadian dollar in the same month. Part of that is simply the US dollar, which tends to fall when commodities rise, but most of it remained after taking the dollar out. The link did not help to forecast, though, because last month's commodity prices said nothing about next month's currency. I use the World Bank's monthly commodity prices and the Bank for International Settlements' exchange rates from January 1984 to December 2025.

## In the Best Months for Commodities, the Australian Dollar Gained the Most

Yu-chin Chen and Kenneth Rogoff set out the idea in a paper of 2003 with the plain title Commodity currencies.[^cr] Australia, Canada and New Zealand sell so much of their exports as raw materials that the world price of those materials acts as a driver of their exchange rates that comes from outside. When coal or copper rise, more money flows into the country for the same exports, and its currency should gain.

To test it I built a basket of twelve commodities whose prices move from month to month: oil, US natural gas, copper, aluminium, nickel, zinc, gold, silver, wheat, maize, soybeans and beef, each with the same weight. Then I sorted the 504 months from 1984 to 2025 into five equal groups, from the months in which the basket fell most to those in which it rose most. The Australian dollar moved with it step by step:

{% capture code_fifths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

basket = ["Crude oil WTI", "Natural gas US", "Copper", "Aluminum", "Nickel", "Zinc", "Gold", "Silver", "Wheat US HRW", "Maize", "Soybeans", "Beef"]

economics = Economics(start_date="1982-01-01", end_date="2025-12-31")

# the World Bank's monthly average prices, and the BIS exchange rates per US dollar
prices = economics.get_commodity_prices(commodity=basket).astype(float)
rates = economics.get_exchange_rates(countries=["Australia", "Canada", "Euro Area"]).astype(float)

# the basket's monthly change: the average log change of the twelve prices
prices.index = prices.index.to_timestamp("M")
change = np.log(prices).diff().mean(axis=1).rename("Basket")

# monthly averages of the daily rates, so both cover the same days; a rise means the currency gained
rates.index = pd.to_datetime(rates.index.astype(str))
currencies = -np.log(rates.ffill().resample("ME").mean()).diff()

months = pd.concat([currencies, change], axis=1).loc["1984-01":"2025-12"].dropna()
months["Fifth"] = pd.qcut(months["Basket"], 5, labels=False) + 1
print(months.groupby("Fifth").mean().round(4))
```
{% endcapture %}
{% include ft-chart.html id="ccy-fifths" src="/assets/data/article-charts.json" label="Average monthly change of the Australian dollar, the Canadian dollar and the euro against the US dollar by fifth of months ranked on the change in commodity prices" code=code_fifths mcp="Using the World Bank monthly commodity prices of Crude oil WTI, Natural gas US, Copper, Aluminum, Nickel, Zinc, Gold, Silver, Wheat US HRW, Maize, Soybeans and Beef, and the BIS exchange rates of Australia, Canada and the Euro Area per US dollar as monthly averages, January 1984 to December 2025, sort the months into five groups by the equal-weighted average change of the twelve prices. What was the average monthly change of each currency against the US dollar in each group?" %}

**In the fifth of months in which commodity prices rose most, by almost 5% on average, the Australian dollar gained 1.7% against the US dollar, twice as much as the euro.** In the fifth in which they fell most it lost 2.1%, again about twice as much as the euro.

The Canadian dollar moved about as much as the euro in those months, which at first looks like no link at all. But the Canadian dollar moves less against the US dollar than most currencies do, in any month, probably because so much of Canada's trade is with the United States. Its swings were about two thirds the size of the euro's, and a larger share of them went with commodity prices. To see that, the US dollar itself has to come out of the comparison.

## After the Dollar and Shares, Three Quarters of the Link Remained

Commodities are priced in US dollars. When the dollar weakens against every currency, the price of a barrel or a tonne in dollars tends to rise, and every currency rises against the dollar at the same time. The euro rose in the good months for commodities for that reason, and the Swiss franc and the pound did too. Shares are the second thing that moves with both: in months when investors buy risk, they buy shares, commodities and the currencies of small open economies together.

I took both out. For each currency I measured how much it moved for a 10% rise in commodity prices, first against the US dollar and then beyond what the dollar did against the other major currencies and what the S&P 500 did in the same month. The euro's link mostly disappeared, the Australian dollar's mostly stayed:

{% capture code_beyond %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics, Toolkit

basket = ["Crude oil WTI", "Natural gas US", "Copper", "Aluminum", "Nickel", "Zinc", "Gold", "Silver", "Wheat US HRW", "Maize", "Soybeans", "Beef"]
majors = ["Euro Area", "Japan", "United Kingdom", "Switzerland"]

economics = Economics(start_date="1982-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1983-01-03", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

prices = economics.get_commodity_prices(commodity=basket).astype(float)
rates = economics.get_exchange_rates(countries=["Australia", "Canada", "Sweden"] + majors).astype(float)
spx = toolkit.get_historical_data()["Close"]

prices.index = prices.index.to_timestamp("M")
change = np.log(prices).diff().mean(axis=1)
rates.index = pd.to_datetime(rates.index.astype(str))
average = rates.ffill().resample("ME").mean()
spx.index = pd.to_datetime(spx.index.astype(str))
shares = np.log(spx[spx.index.dayofweek < 5].squeeze().resample("ME").mean()).diff()

# the change in each currency for a 10% rise in the basket, against the US dollar and beyond the dollar and shares
for country in ["Australia", "Canada", "Sweden", "Euro Area", "Japan"]:
    dollar = np.log(average[[c for c in majors if c != country]]).diff().mean(axis=1)
    currency = -np.log(average[country]).diff()
    drivers = pd.concat([change.rename("Basket"), dollar.rename("Dollar"), shares.rename("S&P 500")], axis=1)
    data = pd.concat([currency.rename("Currency"), drivers], axis=1).loc["1984-01":"2025-12"].dropna()
    simple = sm.OLS(data["Currency"], sm.add_constant(data[["Basket"]])).fit()
    full = sm.OLS(data["Currency"], sm.add_constant(data[["Basket", "Dollar", "S&P 500"]])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
    print(country, round(simple.params["Basket"] * 0.1, 4), round(full.params["Basket"] * 0.1, 4))
    # the same before and after the paper of 2003
    for start, end in [("1984-01", "2002-12"), ("2003-01", "2025-12")]:
        part = data.loc[start:end]
        simple = sm.OLS(part["Currency"], sm.add_constant(part[["Basket"]])).fit()
        full = sm.OLS(part["Currency"], sm.add_constant(part[["Basket", "Dollar", "S&P 500"]])).fit()
        print("   ", start, end, round(simple.params["Basket"] * 0.1, 4), round(full.params["Basket"] * 0.1, 4))
```
{% endcapture %}
{% include ft-chart.html id="ccy-beyond" src="/assets/data/article-charts.json" label="Change in the Australian dollar, Canadian dollar, Swedish krona, euro and yen for a 10 percent rise in commodity prices, against the US dollar and beyond the dollar and the S&P 500" code=code_beyond mcp="Using the World Bank monthly commodity prices of Crude oil WTI, Natural gas US, Copper, Aluminum, Nickel, Zinc, Gold, Silver, Wheat US HRW, Maize, Soybeans and Beef, the BIS exchange rates per US dollar of Australia, Canada, Sweden, the Euro Area, Japan, the United Kingdom and Switzerland, and the S&P 500 (^GSPC), all as monthly averages from January 1984 to December 2025, how much did each currency move against the US dollar for a 10 percent rise in the equal-weighted basket, and how much after allowing for the dollar against the other major currencies and the S&P 500 in the same month?" %}

**After taking out the US dollar and the stock market, a 10% rise in commodity prices still came with a rise of 3.3% in the Australian dollar and 1.6% in the Canadian dollar.** That is about three quarters of what they showed against the US dollar alone, and the dollar's move by itself took away only a tenth. For the euro only a third remained, and the yen, which investors tend to buy when markets fall, did not move with commodities at all.

The Swedish krona sits in between. Sweden exports iron ore and timber, but far more machines and cars, and most of its link went when the dollar and shares were taken out. The Australian and Canadian dollars kept theirs, so for these two currencies commodity prices were a driver of their own, next to the dollar and the mood of markets.

## Over the Long Swings, the Currencies Followed Commodities

Month by month the link is noisy. Over years it shows in the level of the currencies. The real exchange rate measures a currency against those of all its trading partners, weighted by trade and adjusted for inflation, so it says whether a country's goods became dearer or cheaper for the rest of the world. Set against commodity prices after inflation, the real exchange rates of Australia and Canada rose and fell with them over four decades:

{% capture code_swings %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

basket = ["Crude oil WTI", "Natural gas US", "Copper", "Aluminum", "Nickel", "Zinc", "Gold", "Silver", "Wheat US HRW", "Maize", "Soybeans", "Beef"]

economics = Economics(start_date="1982-01-01", end_date="2025-12-31")

# commodity prices after US inflation, and real effective exchange rates from the Global Macro Database
real_prices = economics.get_commodity_prices(commodity=basket, deflate_with="United States").astype(float)
real_rates = economics.get_real_effective_exchange_rate(countries=["Australia", "Canada"]).astype(float)

# the basket as an index of the equal-weighted monthly changes, averaged per year, 2000 = 100
real_prices.index = real_prices.index.to_timestamp("M")
index = np.exp(np.log(real_prices).loc["1984-01":"2025-12"].diff().mean(axis=1).fillna(0).cumsum())
yearly = index.groupby(index.index.year).mean()
yearly = yearly / yearly.loc[2000] * 100

real_rates.index = [int(str(year)[:4]) for year in real_rates.index]
real_rates = real_rates.loc[1984:2025] / real_rates.loc[2000] * 100
print(real_rates.assign(Basket=yearly).round(0))
```
{% endcapture %}
{% include ft-chart.html id="ccy-swings" src="/assets/data/article-charts.json" label="Real effective exchange rates of the Australian and Canadian dollars and real commodity prices, yearly, 1984 to 2025" code=code_swings mcp="Using the World Bank monthly commodity prices of Crude oil WTI, Natural gas US, Copper, Aluminum, Nickel, Zinc, Gold, Silver, Wheat US HRW, Maize, Soybeans and Beef deflated with the US consumer price index, and the real effective exchange rates of Australia and Canada from the Global Macro Database, how did the equal-weighted basket and the two real exchange rates move each year from 1984 to 2025, with 2000 as the base?" %}

**From 2003 to 2011 real commodity prices more than doubled, and the real exchange rate of the Australian dollar rose by about a third.** The Canadian dollar gained about a quarter. When prices fell back after 2011, and oil lost more than half its price between the summer of 2014 and early 2015, both currencies gave up most of their gains.

The currencies followed only part of the way, which fits the idea: a country exports more than commodities, and a boom also draws in imports and capital. The last swing is the weakest. From 2020 to 2022, as economies reopened after the pandemic and Russia's invasion of Ukraine drove up the price of energy, commodity prices rose by almost half after inflation, yet the real exchange rate of Australia rose by less than a tenth. Other forces can hold a currency back, here interest rates in the United States that rose faster than those in Australia. That last point is my reading: the data shows the gap, not its cause.

## The Link Did Not Fade After It Was Published

A pattern often weakens once economists describe it, because investors trade on it. The correlation is a number between -1 and 1 that measures how closely two series move together. Over the five years to each month, it stayed positive after the paper appeared and was highest around the financial crisis:

{% capture code_corr %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

basket = ["Crude oil WTI", "Natural gas US", "Copper", "Aluminum", "Nickel", "Zinc", "Gold", "Silver", "Wheat US HRW", "Maize", "Soybeans", "Beef"]

economics = Economics(start_date="1982-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=basket).astype(float)
rates = economics.get_exchange_rates(countries=["Australia", "Canada", "Euro Area"]).astype(float)

prices.index = prices.index.to_timestamp("M")
change = np.log(prices).diff().mean(axis=1).loc["1984-01":"2025-12"]
rates.index = pd.to_datetime(rates.index.astype(str))
currencies = -np.log(rates.ffill().resample("ME").mean()).diff().loc["1984-01":"2025-12"]

# the correlation over the five years to each month
rolling = currencies[["Australia", "Canada"]].rolling(60).corr(change).dropna()
print(rolling.resample("YE").last().round(2))

# before and after the paper of 2003, and after it without the months of the financial crisis and the pandemic
crisis = pd.date_range("2008-07-31", "2009-06-30", freq="ME").union(pd.date_range("2020-02-29", "2020-05-31", freq="ME"))
for name, part in [("1984-2002", slice("1984", "2002")), ("2003-2025", slice("2003", "2025"))]:
    print(name, currencies.loc[part].corrwith(change.loc[part]).round(2).to_dict())
calm = currencies.drop(crisis).loc["2003":]
print("2003-2025 without crises", calm.corrwith(change.drop(crisis).loc["2003":]).round(2).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="ccy-corr" src="/assets/data/article-charts.json" label="Rolling five-year correlation of the monthly changes of the Australian and Canadian dollars with commodity prices, 1988 to 2025" code=code_corr mcp="Using the World Bank monthly commodity prices of Crude oil WTI, Natural gas US, Copper, Aluminum, Nickel, Zinc, Gold, Silver, Wheat US HRW, Maize, Soybeans and Beef, and the BIS exchange rates of Australia and Canada per US dollar as monthly averages, January 1984 to December 2025, what was the correlation of each currency's monthly change with the equal-weighted basket's change over rolling five-year windows, and before and after 2003?" %}

**Before 2003 the correlation with commodity prices was 0.41 for the Australian dollar and 0.22 for the Canadian dollar, and from 2003 it was 0.64 and 0.57.** Most of that rise came in the five-year windows that include the collapse of Lehman Brothers in September 2008, when commodities, shares and these currencies fell and recovered together.

So the rise says more about the crisis than about the idea. Without the worst months of the financial crisis and of the pandemic in the spring of 2020, the correlation from 2003 is about 0.5 for the Australian dollar and 0.4 for the Canadian, and the euro's correlation with commodities rose by about as much, so commodity prices came to move more with the dollar and with markets in general. In the five years to 2025 both currencies were back near their level before 2003, at 0.40 and 0.24. What the test does show is that the link did not fade once it was published: for the Australian dollar it was there in every five-year window from 1988 to 2025.

## Last Month's Commodity Prices Said Nothing About Next Month

The textbook view on exchange rates is that they are very hard to forecast. Richard Meese and Kenneth Rogoff showed in 1983 that the economic models of the time forecast exchange rates no better than assuming no change at all.[^mr] A strong link in the same month doesn't contradict that, because to use it you would need to know the month's commodity prices in advance.

What about the month before? For each month from 2000 I fitted the link on all earlier months and used the basket's change of the previous month to call the direction of the currency in the next. The same test with the month itself shows what the link is worth when you do know the commodity move:

{% capture code_forecast %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

basket = ["Crude oil WTI", "Natural gas US", "Copper", "Aluminum", "Nickel", "Zinc", "Gold", "Silver", "Wheat US HRW", "Maize", "Soybeans", "Beef"]

economics = Economics(start_date="1982-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=basket).astype(float)
rates = economics.get_exchange_rates(countries=["Australia", "Canada"]).astype(float)

prices.index = prices.index.to_timestamp("M")
change = np.log(prices).diff().mean(axis=1)
rates.index = pd.to_datetime(rates.index.astype(str))
rates = rates.ffill()
same_month = -np.log(rates.resample("ME").mean()).diff()
# month-end rates for the forecast, so the commodity month is over before the currency month starts
next_month = -np.log(rates.resample("ME").last()).diff()


def share_right(currency, signal):
    data = pd.concat([currency.rename("y"), signal.rename("x")], axis=1).loc["1984-01":"2025-12"].dropna()
    right = []
    for month in data.loc["2000-01":].index:
        fit = sm.OLS(data.loc[:month, "y"].iloc[:-1], sm.add_constant(data.loc[:month, "x"].iloc[:-1])).fit()
        forecast = fit.params["const"] + fit.params["x"] * data.loc[month, "x"]
        right.append(np.sign(forecast) == np.sign(data.loc[month, "y"]))
    return np.mean(right)


for country in ["Australia", "Canada"]:
    print(country, round(share_right(next_month[country], change.shift(1)), 3), round(share_right(same_month[country], change), 3))

# the other direction: this month's currency change against the basket's change of the month after next
for country in ["Australia", "Canada"]:
    data = pd.concat([change.shift(-2).rename("y"), next_month[country].rename("x")], axis=1).loc["1984-01":"2025-12"].dropna()
    fit = sm.OLS(data["y"], sm.add_constant(data["x"])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
    print(country, "currency to commodities", round(fit.params["x"], 3), round(fit.tvalues["x"], 2))
```
{% endcapture %}
{% include ft-chart.html id="ccy-forecast" src="/assets/data/article-charts.json" label="Share of months from 2000 to 2025 in which a regression on commodity prices called the direction of the Australian and Canadian dollars right, with the month before and with the same month" code=code_forecast mcp="Using the World Bank monthly commodity prices of Crude oil WTI, Natural gas US, Copper, Aluminum, Nickel, Zinc, Gold, Silver, Wheat US HRW, Maize, Soybeans and Beef and the BIS exchange rates of Australia and Canada per US dollar from January 1984 to December 2025, did the equal-weighted basket's change in one month help to forecast the change of either currency from the end of that month to the end of the next, for every month from 2000?" %}

**With the commodity prices of the month before, the direction of both currencies was called right in half of the months from 2000 to 2025, the same as tossing a coin.** With the same month's prices it was right in about two thirds of the months, but those prices are only known once the month is over.

Forecasts from last month's commodity prices also missed by as much as simply assuming no change. Chen, Rogoff and Barbara Rossi found in a paper of 2008, published in 2010, that the link runs more the other way, with the currencies of commodity exporters helping to forecast commodity prices. The reverse, commodity prices forecasting exchange rates, they found "notably less robust".[^crr] My reading is that the currency market reacts to news about commodities within the month, so by the time the month's average price is known, the currency has already moved.

## One Commodity or a Contract Price Hides Part of the Link

Two choices in the test change what it finds. The first is the commodity. It is tempting to test the Canadian dollar against oil alone, but oil followed it less closely than the broad basket did, before 2003 and after:

{% capture code_baskets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

basket = ["Crude oil WTI", "Natural gas US", "Copper", "Aluminum", "Nickel", "Zinc", "Gold", "Silver", "Wheat US HRW", "Maize", "Soybeans", "Beef"]
australia = ["Iron ore cfr spot", "Coal Australian", "Liquefied natural gas Japan", "Gold", "Wheat US HRW", "Beef", "Aluminum"]

economics = Economics(start_date="1982-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=sorted(set(basket + australia))).astype(float)
rates = economics.get_exchange_rates(countries=["Australia", "Canada"]).astype(float)

prices.index = prices.index.to_timestamp("M")
changes = np.log(prices).diff()
rates.index = pd.to_datetime(rates.index.astype(str))
currencies = -np.log(rates.ffill().resample("ME").mean()).diff()

pairs = {
    "Australia, broad": (currencies["Australia"], changes[basket].mean(axis=1)),
    "Australia, exports": (currencies["Australia"], changes[australia].mean(axis=1)),
    "Canada, broad": (currencies["Canada"], changes[basket].mean(axis=1)),
    "Canada, oil": (currencies["Canada"], changes["Crude oil WTI"]),
}
for name, (currency, signal) in pairs.items():
    data = pd.concat([currency, signal], axis=1).loc["1984-01":"2025-12"].dropna()
    print(name, round(data.loc[:"2002"].corr().iloc[0, 1], 2), round(data.loc["2003":].corr().iloc[0, 1], 2))

# the share of months before 2003 in which a price did not change, because it was set in a contract
print((changes[australia].loc["1984":"2002"].abs() < 0.001).mean().round(2))
```
{% endcapture %}
{% include ft-chart.html id="ccy-baskets" src="/assets/data/article-charts.json" label="Correlation of the Australian and Canadian dollars with different commodity baskets, 1984 to 2002 and 2003 to 2025" code=code_baskets mcp="Using the World Bank monthly commodity prices and the BIS exchange rates of Australia and Canada per US dollar as monthly averages, what was the correlation of the Australian dollar's monthly change with an equal-weighted basket of Iron ore cfr spot, Coal Australian, Liquefied natural gas Japan, Gold, Wheat US HRW, Beef and Aluminum, and of the Canadian dollar's with Crude oil WTI, from 1984 to 2002 and from 2003 to 2025?" %}

**Before 2003 the Canadian dollar's correlation with oil was only 0.10, and from 2003 it was 0.46, both below the broad basket's 0.22 and 0.57.** A test on one commodity misses the rest of what a country sells, and gives a weaker link than it really has.

The second choice is the price. A basket of Australia's own main exports, with iron ore, coal and gas, follows the Australian dollar less closely than the broad basket does. Before 2003 the World Bank's iron ore price did not change at all in nine months out of ten, and the coal price in six out of ten. A price that rarely changes can't show a link with a currency that moves every day. That is why I used commodities whose prices move from month to month, with the cost that the basket is not Australia's or Canada's own.

## What This Means for a Currency Manager

From 1984 to 2025 the Australian and Canadian dollars rose and fell with commodity prices in the same month, and most of that link remained after the US dollar and the stock market were taken out. It also held after the idea was published. For a portfolio manager, that makes a commodity currency a commodity exposure: **an investor who counts in US dollars and holds Australian bonds or shares without a currency hedge also carries about 4% of currency loss for every 10% fall in commodity prices, on top of what the assets themselves do.** In a stress test with a fall in commodity prices, the currency belongs in the scenario.

The link gives no timing rule, though. Last month's commodity prices told you nothing about next month's currency, so the link helps to explain a move after it happened and to size a risk, not to trade one. Next to that, it changes over time: the Canadian dollar followed commodities far more closely after 2003 than before, and in the commodity rise after the pandemic the Australian dollar barely followed. The series to watch are the prices of what the country exports at the time, the US dollar against the other major currencies, and the gap between interest rates at home and in the United States.

[^cr]: [Yu-chin Chen and Kenneth Rogoff, Commodity currencies, Journal of International Economics 60(1), 2003](https://doi.org/10.1016/S0022-1996(02)00072-7){:target="_blank"}
[^mr]: [Richard Meese and Kenneth Rogoff, Empirical exchange rate models of the seventies: Do they fit out of sample?, Journal of International Economics 14, 1983](https://doi.org/10.1016/0022-1996(83)90017-X){:target="_blank"}
[^crr]: [Yu-chin Chen, Kenneth Rogoff and Barbara Rossi, Can Exchange Rates Forecast Commodity Prices?, NBER Working Paper 13901, 2008 (Quarterly Journal of Economics, 2010)](https://www.nber.org/papers/w13901){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly commodity prices (Commodity Price Data, The Pink Sheet), nominal and deflated with the US consumer price index; the Bank for International Settlements' daily exchange rates per US dollar of Australia, Canada, Sweden, the euro area, Japan, the United Kingdom and Switzerland; the real effective exchange rates of Australia and Canada from the Global Macro Database (yearly); and daily closes of the S&P 500 via Yahoo Finance. The data runs from January 1984, the first month after the Australian dollar was floated, to December 2025.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars. The basket is the equal-weighted average of the monthly log changes of WTI crude oil, US natural gas, copper, aluminium, nickel, zinc, gold, silver, US hard red winter wheat, maize, soybeans and beef, twelve commodities whose prices change from month to month over the whole period. The BIS rates are units of each currency per US dollar; I inverted them so that a rise means the currency gained. The euro before 1999 is the BIS series for the euro area. The real effective exchange rate weights a currency against those of the country's trading partners and adjusts for inflation.

**What I did to it:** the exchange rates and the S&P 500 are monthly averages of the daily values, to match the Pink Sheet, which makes the monthly changes slightly autocorrelated; the t-values therefore use Newey-West standard errors with three lags. The five groups hold about 100 of the 504 months each. In the regression on the basket, the US dollar and the S&P 500, the slope is 0.33 for the Australian dollar (t-value 9.8) and 0.16 for the Canadian dollar (t-value 8.3), against 0.43 and 0.22 on the basket alone; for the euro it falls from 0.19 to 0.06. The dollar in that regression is the average change of the US dollar against the euro, yen, pound and Swiss franc, leaving out the currency being tested. The forecast test uses month-end rates: the basket's average change in one month against the currency's change from the end of that month to the end of the next. It is fitted on an expanding window from January 1984 and tested on the 312 months from January 2000; its forecast error is 1.00 times that of no change for the Australian dollar and 1.00 for the Canadian dollar, and over all months last month's basket has a t-value of 1.9 and 1.1. The crisis months left out in the sensitivity check are July 2008 to June 2009 and February to May 2020. On the basket alone, a 10% rise came with 4.0% in the Australian dollar before 2003 and 4.4% from 2003 (0.95% and 2.7% for the Canadian dollar); with the dollar and the S&P 500 added, 3.8% and 2.5% (0.9% and 1.5%). The reverse direction does not show in this monthly data either: the currencies' month-end change does not forecast the basket's change of the month after next (t-values 0.7 and 0.5). For the long swings the basket is deflated with the US consumer price index, averaged per year and set to 100 in 2000; the correlation of the yearly changes with the real exchange rate is 0.63 for Australia and 0.66 for Canada.

**Limits:** equal weights are a simplification; the central banks of Australia and Canada weight their own commodity indices by export values, with iron ore, coal and gas in Australia's and oil in Canada's, and those prices were set in contracts for much of the period. The World Bank has no dairy prices, so New Zealand, which Chen and Rogoff also studied, is left out. The split at 2003 follows the paper's publication, not the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the World Bank's commodity prices, the BIS exchange rates and the Global Macro Database's real exchange rates ([Economics docs](/projects/financetoolkit/docs/economics)) and the S&P 500's prices. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Yu-chin Chen, Kenneth Rogoff and Barbara Rossi, [Can Exchange Rates Forecast Commodity Prices?](https://www.nber.org/papers/w13901){:target="_blank"} (NBER Working Paper 13901, 2008), on the link in the other direction and why it is stronger. [Why Australia floated its dollar in 1983](/articles/australia-dollar-float-1983), on how the currency came to float. [Does a strong dollar hurt emerging markets?](/articles/dollar-emerging-markets), on the US dollar as a driver of other markets.

{% include ft-charts-script.html %}
