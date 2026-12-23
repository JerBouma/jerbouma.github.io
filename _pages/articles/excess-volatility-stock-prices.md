---
title: "Excess Volatility: Do Stock Prices Move Too Much?"
seo_title: "Shiller's Excess Volatility Test on US Stocks, 1871 to 2025"
date: 2033-11-15 15:00:00 +0100
last_modified_at: 2033-11-15
permalink: /articles/excess-volatility-stock-prices
excerpt: "From 1871 to 1979, US share prices swung about four times as much as the dividends that followed could justify. The famous test behind that number is weaker than it looks, but prices also moved about one and a half times as much as dividends before 1980, and two to two and a half times as much after."
description: "Shiller's excess volatility test on US stocks from 1871 to 2025: prices swung far more than later dividends justified, though the test itself is fragile."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "If a share price is the value of the dividends to come, it should move less than those dividends do. In 1981 Robert Shiller showed that US prices moved far more, and the debate about why has never quite ended."
key_points:
  - "From 1871 to 1979, US share prices swung around their trend about four times as much as the value of the dividends that were actually paid afterwards. Robert Shiller found 5.6 times with his version of the data."
  - "That famous test is fragile: a price that always moves exactly with dividends fails it too when dividends wander without a trend, and about one in twelve such random histories fails it as badly as the US did."
  - "A simpler check holds up: over one to ten years, prices moved about one and a half times as much as dividends before 1980 and two to two and a half times as much after, because dividends became much calmer while prices did not."
cover:
  image: /assets/images/articles/excess-volatility-stock-prices/cover.jpg
  alt: "Black and white photograph of a seismograph with a large drum wound with recording paper and a thin pen arm, on a marble table in an observatory."
  credit: "Measuring earthquakes in the Vesuvius Observatory, Naples, Willem van de Poll, 1938, CC0 (Nationaal Archief, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Het_meten_van_aardwerkingen_in_het_Observatorium,_Bestanddeelnr_191-1395.jpg"
  position: "40% 55%"
  creator: "Willem van de Poll"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

Between January 1929 and January 1932, in the stock market crash and the first years of the Great Depression, US shares lost about 60% of their value after inflation. The dividends their companies went on to pay in all the decades after it, valued at one constant rate, were worth about the same in 1932 as in 1929.

Do stock prices move more than the dividends that follow can justify? On the long US data they do: from 1871 to 1979 prices swung about four times as much as the value of the dividends that were actually paid afterwards (1.8 times with the data to 2025), and over one to ten years they moved one and a half to two and a half times as much as dividends. That matters because a share price is meant to be the value of the cash shareholders will receive, so swings beyond what that cash explains must come from changes in the return investors ask for, or from mistakes. Excess volatility does not mean that prices have nothing to do with value, or that the market is easy to beat. The well-known test behind the first number turns out to be fragile, though, so the second one matters as much. I use Robert Shiller's monthly data on the S&P Composite and its dividends, from January 1871 to December 2025.

## A Price Should Swing Less Than What It Forecasts

In the simplest model of the stock market, the price is what all the dividends investors expect are worth today. Money that arrives later counts for less, and in this model the rate at which it is marked down, the discount rate, stays the same over time. Robert Shiller turned that into a test in 1981.[^shiller] He computed what he called the ex post rational price, p\*: the value in each year of the dividends that were actually paid afterwards, which nobody could know at the time. I also call it the value of later dividends. The price is a forecast of p\*, and a good forecast swings less than the thing it forecasts. Shiller asked what we would think of a weather forecaster whose forecasts swung wildly while the temperature itself hardly moved.

Put next to each other, the two series look nothing alike:

{% capture code_pstar %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)

# real price in January and the real dividends paid in each year
price = shiller.loc[shiller.index.month == 1, "Real Price"]
price.index = price.index.year
dividend = shiller["Real Dividend"].groupby(shiller.index.year).mean()


def ex_post_rational_price(start, end, terminal_multiple=1.0, cash=None):
    # Shiller (1981): divide both by the long-run growth trend of the price, discount at the
    # average dividend over the average price, and value the dividends after the end at the average price
    p, d = price.loc[start:end], (dividend if cash is None else cash).loc[start:end]
    t = np.arange(len(p))
    trend = np.exp(np.polyfit(t, np.log(p.values), 1)[0]) ** t
    p_detrended, d_detrended = p.values / trend, d.values / trend
    rate = d_detrended.mean() / p_detrended.mean()
    p_star, value = np.empty(len(p)), p_detrended.mean() * terminal_multiple
    for i in range(len(p) - 1, -1, -1):
        value = (value + d_detrended[i]) / (1 + rate)
        p_star[i] = value
    scale = 100 / p_detrended.mean()
    return pd.DataFrame({"Price": p_detrended * scale, "p*": p_star * scale}, index=p.index)


paper = ex_post_rational_price(1871, 1979)
full = ex_post_rational_price(1871, 2025)

print(paper.std()["Price"] / paper.std()["p*"], full.std()["Price"] / full.std()["p*"])
print(price[1932] / price[1929] - 1)

# sensitivity: half or twice the value after the last year, and a fixed share of earnings instead of dividends
earnings = shiller["Real Earnings"].groupby(shiller.index.year).mean()
payout = (dividend / earnings).loc[1871:1979].mean()
for frame in [ex_post_rational_price(1871, 1979, 0.5), ex_post_rational_price(1871, 1979, 2.0), ex_post_rational_price(1871, 1979, cash=earnings * payout)]:
    print(frame.std()["Price"] / frame.std()["p*"])
```
{% endcapture %}
{% include ft-chart.html id="exv-pstar" src="/assets/data/article-charts.json" label="US real share price and the value of later dividends, both against the price's long-run trend, 1871 to 2025" code=code_pstar mcp="Using Shiller's US stock market data, what were the real price and the real dividend of the S&P Composite in January of 1906, 1921, 1929 and 1932?" %}

**From 1871 to 1979 the price swung about four times as much as p*.** Shiller wrote that prices were "five to thirteen times too high" in their volatility, with 5.6 times for this index. He removed inflation with wholesale prices. With the same method on the version of his data that runs to 2025, which uses consumer prices, I get 3.8.

The crash of 1929 is the clearest case, and Shiller used it himself: the fall "could not be rationalized in terms of subsequent dividends". Real dividends did fall in the 1930s, but not for long enough to change the value of decades of dividends by much. The same goes for the slide from 1906 to 1921, years of war and high inflation, when the real price lost about two thirds and p* hardly moved.

## A Rational Price Can Fail the Same Test

The test has a weak spot. To compare the two series, Shiller first divides both by the long-run growth trend of the price. That only works if dividends return to such a trend. Dividends could instead wander like a random walk, where each year's change starts from wherever the last one ended and nothing pulls them back. A fall in dividends is then permanent, and a rational price should fall with it, all the way.

To see how much that matters, I made 5,000 random histories of 109 years in which dividends wander like that, with the growth and the yearly swings of the real US dividend from 1871 to 1979. In each of them the price is always the same multiple of the dividend, so it never moves more than the news about dividends justifies. Then I put every history through the same test:

{% capture code_random %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)

dividend = shiller["Real Dividend"].groupby(shiller.index.year).mean()
growth = np.log(dividend).diff().loc[1872:1979]

rng = np.random.default_rng(1981)
ratios = []
for _ in range(5000):
    # dividends that follow a random walk, and a price that is always the dividend divided by 4.5%
    d = np.exp(np.concatenate([[0], np.cumsum(rng.normal(growth.mean(), growth.std(), 108))]))
    p = d / 0.045
    t = np.arange(109)
    trend = np.exp(np.polyfit(t, np.log(p), 1)[0]) ** t
    p_detrended, d_detrended = p / trend, d / trend
    rate = d_detrended.mean() / p_detrended.mean()
    p_star, value = np.empty(109), p_detrended.mean()
    for i in range(108, -1, -1):
        value = (value + d_detrended[i]) / (1 + rate)
        p_star[i] = value
    ratios.append(p_detrended.std() / p_star.std())

ratios = np.array(ratios)
print(np.median(ratios), (ratios > 1).mean(), (ratios >= 3.84).mean())

# the same test when dividends return to their trend and the price is the value of the dividends then expected
rng_trend = np.random.default_rng(1979)
rate_trend = 0.0462 + growth.mean()  # Shiller's discount rate for 1871 to 1979 plus trend growth
horizon = np.arange(400)
trend_ratios = []
for _ in range(1000):
    shocks = rng_trend.normal(0, growth.std(), 109)
    gap = np.zeros(109)
    for i in range(1, 109):
        gap[i] = 0.9 * gap[i - 1] + shocks[i]
    d = np.exp(growth.mean() * np.arange(109) + gap)
    p = np.array([np.sum((1 + rate_trend) ** -(horizon + 1) * np.exp(growth.mean() * (i + horizon) + 0.9 ** horizon * gap[i])) for i in range(109)])
    t = np.arange(109)
    trend = np.exp(np.polyfit(t, np.log(p), 1)[0]) ** t
    p_detrended, d_detrended = p / trend, d / trend
    rate = d_detrended.mean() / p_detrended.mean()
    p_star, value = np.empty(109), p_detrended.mean()
    for i in range(108, -1, -1):
        value = (value + d_detrended[i]) / (1 + rate)
        p_star[i] = value
    trend_ratios.append(p_detrended.std() / p_star.std())

print(np.median(trend_ratios), np.max(trend_ratios))
```
{% endcapture %}
{% include ft-chart.html id="exv-random" src="/assets/data/article-charts.json" label="Shiller's test on 5,000 random histories with rational prices" code=code_random mcp="Using Shiller's US stock market data, take the monthly real dividend of the S&P Composite from January 1871 to December 1979 and average it per year. What were the average and the standard deviation of the yearly growth of that average from 1872 to 1979, measured as the change in its logarithm?" %}

**Every one of the random histories broke Shiller's limit, and in a typical one the price swung almost three times as much as p*.** About one in twelve swung as much as the US price did, so in a world of wandering dividends the US result could simply be chance. If dividends do return to a trend, as Shiller assumed, a rational price usually stays near or below the limit, and none of 1,000 such histories came close to the US result. The level test can't tell those two worlds apart, which is why it needs a second test that doesn't depend on the trend.

## Prices Moved More Than Dividends, Most of All After 1980

That second test is simple. If the return investors ask for stays the same and dividends wander, the price stays the same multiple of the dividend, so a 10% fall in dividends comes with a 10% fall in the price and no more. The swings of prices and dividends should then be about equal. Measured over one, five and ten years, they were not:

{% capture code_swings %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)

december = shiller[shiller.index.month == 12]
december.index = december.index.year
log_price = np.log(december["Real Price"])
log_dividend = np.log(december["Real Dividend"])

# swings of the real price over those of the real dividend, over one, five and ten years
for horizon in (1, 5, 10):
    price_change = log_price.diff(horizon)
    dividend_change = log_dividend.diff(horizon)
    for start, end in [(1871 + horizon, 1979), (1980, 2025)]:
        print(horizon, start, end, price_change.loc[start:end].std() / dividend_change.loc[start:end].std())
```
{% endcapture %}
{% include ft-chart.html id="exv-swings" src="/assets/data/article-charts.json" label="Swings of US real share prices divided by swings of real dividends, over one, five and ten years" code=code_swings mcp="Using Shiller's US stock market data, what was the standard deviation of the yearly change in the real price and in the real dividend of the S&P Composite from 1872 to 1979 and from 1980 to 2025, measured from December to December?" %}

**Before 1980 prices moved about one and a half times as much as dividends, and after 1980 two to two and a half times as much.** The gap grew because dividends became much calmer, while prices moved about as much as before. In a typical year the real dividend moved about 13% before 1980 and about 6% after, while the real price moved about 19% and 16%.

The same gap shows up in the price-to-dividend ratio, which would stay flat if prices only followed dividends:

{% capture code_ratio %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)

december = shiller[shiller.index.month == 12]
price_dividend = december["Real Price"] / december["Real Dividend"]
price_dividend.index = price_dividend.index.year

print(price_dividend.loc[:1979].min(), price_dividend.loc[:1979].max(), price_dividend.loc[1980:].median())
```
{% endcapture %}
{% include ft-chart.html id="exv-ratio" src="/assets/data/article-charts.json" label="Price-to-dividend ratio of US shares, 1871 to 2025" code=code_ratio mcp="Using Shiller's US stock market data, what was the price-to-dividend ratio of the S&P Composite in each December from 1871 to 2025?" %}

Before 1980 the ratio moved between about 10 and 37. Those years give the cleanest picture. From the 1980s companies paid out more and more through share buybacks, where they buy their own shares, and that lifted the ratio for reasons that have nothing to do with excess volatility. Where those swings went is the subject of [whether dividend yields predict stock returns](/articles/dividend-yield-predict-returns): a high price compared with dividends was followed by lower returns in the next decade, and hardly at all by faster dividend growth.

## Changing Interest Rates Do Not Close the Gap

The obvious way to save the model is to let the discount rate change. If investors asked for a higher return when interest rates were high, prices should fall when rates rise, even with the same dividends. To test this, I discounted the dividends with the long-term interest rate after inflation plus a fixed extra return for holding shares. That rate has the same average as before but rises and falls with bond yields:

{% capture code_rates %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)

january = shiller[shiller.index.month == 1]
january.index = january.index.year
dividend = shiller["Real Dividend"].groupby(shiller.index.year).mean()

# real long-term rate: the bond yield minus the average inflation of the ten years before
inflation = (january["Consumer Price Index"] / january["Consumer Price Index"].shift(10)) ** 0.1 - 1
real_rate = (january["Long Interest Rate"] - inflation).loc[1881:1979].values

p, d = january["Real Price"].loc[1881:1979], dividend.loc[1881:1979]
t = np.arange(len(p))
trend = np.exp(np.polyfit(t, np.log(p.values), 1)[0]) ** t
p_detrended, d_detrended = p.values / trend, d.values / trend
rate = d_detrended.mean() / p_detrended.mean()

result = {}
for name, rates in [("p*, constant rate", np.full(len(p), rate)), ("p*, interest rates", real_rate - real_rate.mean() + rate)]:
    p_star, value = np.empty(len(p)), p_detrended.mean()
    for i in range(len(p) - 1, -1, -1):
        value = (value + d_detrended[i]) / (1 + rates[i])
        p_star[i] = value
    result[name] = p_star * 100 / p_detrended.mean()

result = pd.DataFrame(result, index=p.index)
result["Price"] = p_detrended * 100 / p_detrended.mean()
print(result.std()["Price"] / result.std(), result.corr()["Price"])
```
{% endcapture %}
{% include ft-chart.html id="exv-rates" src="/assets/data/article-charts.json" label="US real share price and the value of later dividends at a constant rate and at interest rates, 1881 to 1979" code=code_rates mcp="Using Shiller's US stock market data, what were the long interest rate, the consumer price index and the real price of the S&P Composite in January of each year from 1881 to 1979?" %}

**With interest rates in the discount rate, p* swings far more, but it moves at the wrong times.** From 1881 to 1979 the price swung five times as much as p* at a constant rate, and twice as much as p* at interest rates. The smaller gap does not help, because the price tended to move in the same direction as the first version of p* and, if anything, in the opposite direction to the second. Through the crash of 1929 to 1932, p* at interest rates even rose a little. Shiller reached the same verdict with short-term rates in 1981: the movements in interest rates that would justify the prices are far larger than any that were seen.

That leaves two readings that the data can't separate. Either the return investors demand from shares changes a lot by itself, for reasons that bond yields don't capture, such as how much risk people are willing to carry after a crash. Or prices overshoot and come back. John Cochrane, who leans to the first reading, summed up the research since Shiller in 2011: "Now it seems all price-dividend variation corresponds to discount-rate variation."[^cochrane] Eugene Fama, the best-known defender of efficient markets, and Robert Shiller shared the Nobel prize in economics in 2013, together with Lars Peter Hansen, for their work on asset prices.

## Where It Misleads

### The Value After the Last Year Shapes p*

p* needs a value for the dividends after the end of the data. For this Shiller took the average detrended price, which is the average price once the growth trend is taken out. If I halve or double that value, the price swings only about twice as much as p* or less over 1871 to 1979, instead of about four times. On the full data to 2025 the figure is only 1.8 times. Part of that lower figure comes from the same weakness: from about 2000 on, half or more of p* is the assumed value after 2025 and not dividends that were paid. Shiller's test says the most about the years far from the end of the data, and little about recent decades.

### Dividends Are Not All the Cash

Since the 1980s, US companies have returned a growing share of their cash through buybacks, and boards keep dividends smooth on purpose. Both make dividends calmer than the cash that reaches shareholders, which flatters the gap after 1980. Swapping dividends for a fixed share of earnings, which captures all the profit and not only what is paid out, gives a gap of 4.0 times for 1871 to 1979. That is about the same as with dividends, so before 1980 the choice of payout measure does not change the result. Yearly earnings swing even more than prices, also before 1980, but over decades those swings largely cancel out.

### A Long Sample Is Still Few Independent Decades

155 years sounds like a lot, but a test about values that depend on decades of dividends has only about 15 separate decades to work with, ten of them before 1980. The same goes for the ten-year swings of prices against dividends. The yearly swings rest on far more observations, so they carry the most weight here, with the five- and ten-year ones pointing the same way.

## What This Means for a Valuation Model

The textbook view holds: a share is worth the cash it will pay, and market prices are hard to beat. What the data adds is that most changes in prices are not news about that cash. Over one to ten years US prices moved one and a half to two and a half times as much as dividends, and the price-to-dividend ratio moved between about 10 and 37 before buybacks changed it. Most of a price move is a change in what investors pay for each dollar of dividends. Research since Shiller, and the dividend yield data, suggest that later returns, much more than later dividends, made up for those changes.

For a valuation model that means the discount rate does most of the work, whatever moves it. A model that holds the discount rate fixed and only updates cash flows will explain little of what prices do, and a fall in the market should not be read as a forecast of lower dividends. **Treat a large move in the price of the whole market as a change in the expected return first, and as news about cash flows second.** Over a decade that change mattered: after a high price compared with dividends, returns were lower. As a forecast it has its limits, though, and since the late 1980s a forecast built on the dividend yield did worse than simply assuming the average return.

What would weaken the finding is a long stretch in which prices and payouts move together, with a price-to-dividend ratio that stays flat while dividends rise and fall. The series to watch is how much more prices swing than total payouts, dividends plus buybacks.

[^shiller]: [Robert Shiller, Do Stock Prices Move Too Much to be Justified by Subsequent Changes in Dividends?, American Economic Review, 1981](https://www.jstor.org/stable/1802789){:target="_blank"}
[^cochrane]: [John Cochrane, Presidential Address: Discount Rates, Journal of Finance, 2011](https://www.johnhcochrane.com/s/AFA_pres_speech.pdf){:target="_blank"}

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}: the monthly S&P Composite price, its dividends and earnings over the past twelve months, the consumer price index and the long-term government bond yield, from January 1871 to December 2025. 

**How the series are built:** prices, dividends and earnings are in real terms, deflated with the consumer price index. For p* I use the price in January and the average of the monthly real dividend in each year, as Shiller did with yearly data. The swings of prices against dividends use December values of the real price and the twelve-month real dividend.

**What I did to it:** p* follows Shiller (1981): price and dividends are divided by the exponential trend of the price fitted over the sample, the discount rate is the average detrended dividend over the average detrended price (4.6% a year for 1871 to 1979, on top of trend growth of about 1.4%), and the value after the last year is the average detrended price. Swings are standard deviations around the trend. The interest-rate version replaces the constant rate with the real long-term rate (the bond yield minus the average inflation of the ten years before) plus a constant, from 1881. The random histories draw yearly real dividend growth from a normal distribution with the mean (1.2%) and standard deviation (10.1%) of 1872 to 1979; in about 8.7% of them the ratio reached the US value of 3.84. In the 1,000 histories where dividends return to their trend (90% of the gap to the trend left after a year) and the price is the present value of expected dividends, the median ratio is 0.89 and the highest 2.2. The swings over five and ten years use overlapping windows.

**Limits:** the index changed from a broad Cowles index to the S&P 500, so the dividends belong to a changing portfolio. Dividends before 1926 are yearly figures spread over the months. The real long-term rate is a rough proxy, because investors' expected inflation is not observed. No taxes or buybacks are included, and the price-to-dividend ratio after 1980 is lifted by the shift to buybacks.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Robert Shiller, [Do Stock Prices Move Too Much to be Justified by Subsequent Changes in Dividends?](https://www.jstor.org/stable/1802789){:target="_blank"} (American Economic Review, 1981). John Cochrane, [Presidential Address: Discount Rates](https://www.johnhcochrane.com/s/AFA_pres_speech.pdf){:target="_blank"} (Journal of Finance, 2011).

{% include ft-charts-script.html %}
