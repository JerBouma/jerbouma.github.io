---
title: "The Gordon Growth Model Tested on 155 Years of Prices"
seo_title: "Gordon Growth Model Test: US Stocks Since 1871"
date: 2030-02-26 15:00:00 +0100
last_modified_at: 2027-11-25
permalink: /articles/gordon-growth-model-test
excerpt: "Dividends and their growth explain most of what US shares returned since 1871. For a single moment the model is far less certain: the price of December 2025 only makes sense with faster dividend growth than ever seen, or with a lower return than in the past."
description: "Gordon growth model test on US stocks from 1871 to 2025: dividends and their growth explain most of the return, and the price of 2025 assumes record dividend growth."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A share is worth the dividends it will pay, and one short formula turns that idea into a price. It describes a century and a half very well, as long as nobody asks it for the value on one particular day."
key_points:
  - "From 1871 to 2025 US shares returned about 7% a year after inflation, and dividends and their growth account for about 6 percentage points of it."
  - "The price of December 2025 only makes sense if dividends grow faster than in any 30 years on record, forever, or if investors accept a lower return than in the past."
  - "As a forecast of the return over the next 20 years, the model was almost two percentage points a year too low from 1960 onwards, mostly because investors kept paying more for each dollar of dividend, which the model leaves out."
cover:
  image: /assets/images/articles/gordon-growth-model-test/cover.jpg
  alt: "Painting of a woman in a white cap milking a brown and white cow in a dark barn, with a second cow, wooden tubs and a ladder around them."
  credit: "Gerard ter Borch, A Maid Milking a Cow in a Barn, about 1652 to 1654, J. Paul Getty Museum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Gerard_ter_Borch_(Dutch_-_A_Maid_Milking_a_Cow_in_a_Barn_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Gerard ter Borch"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In June 1932 an investor paid $7 for every dollar of yearly dividend on the American stock index. In December 2025 the price was $88.

According to the Gordon growth model both prices can be right, if the buyers of 2025 expect much faster dividend growth or accept a much lower return than those of 1932. Over the long run the model does well, as dividends and their growth explain most of what US shares returned since 1871. For the value at one moment it is far less useful, because the answer depends on two numbers that nobody knows.

The idea behind it is that a share is worth all the cash it will ever pay, where cash that arrives later counts for less today. I take that idea as given. What I test is the shortcut in which dividends grow at the same rate forever. It matters because the same formula sits in the last step of nearly every discounted cash flow valuation. I use Robert Shiller's US stock market data from 1871 to 2025 and the dividends of 27 large companies. Returns and growth rates are after inflation unless I say otherwise.

## Dividends and Their Growth Explain Most of the Return

John Burr Williams wrote in 1938 that a share gets its value from its dividends, and he [made the point with a rhyme](https://rpc.cfainstitute.org/blogs/enterprising-investor/2012/dividend-investing-and-the-lasting-influence-of-john-burr-williams-the-theory-of-investment-value){:target="_blank"} that starts with "a cow for her milk". The short formula carries the name of Myron Gordon, who published it with Eli Shapiro in [Capital Equipment Analysis: The Required Rate of Profit](https://ideas.repec.org/a/inm/ormnsc/v3y1956i1p102-110.html){:target="_blank"} in 1956. The value is next year's dividend divided by the required return minus the growth rate, where the required return is what an investor wants to earn on the share each year.

Turned around, the return is the dividend yield plus the growth of the dividend. What shares really returned has a third part, which is the change in what investors pay for a dollar of dividend:

{% capture code_parts %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
price, dividend = shiller["Real Price"], shiller["Real Dividend"]
wealth = shiller["Real Total Return Price"]


def per_year(series, start, end):
    months = (pd.Period(end, "M") - pd.Period(start, "M")).n
    return (series[end] / series[start]) ** (12 / months) - 1


parts = {}
for start, end in [("1871-01", "2025-12"), ("1871-01", "1959-12"), ("1959-12", "2025-12")]:
    total = per_year(wealth, start, end)
    parts[f"{start} to {end}"] = {
        "Dividends received": (1 + total) / (1 + per_year(price, start, end)) - 1,
        "Dividend growth": per_year(dividend, start, end),
        "Higher price per dollar of dividend": per_year(price / dividend, start, end),
        "Return": total,
    }
parts = pd.DataFrame(parts).T
parts["Model only"] = (1 + parts["Dividends received"]) * (1 + parts["Dividend growth"]) - 1
```
{% endcapture %}
{% include ft-chart.html id="ggm-parts" src="/assets/data/article-charts.json" label="Return on US shares per year after inflation split into dividends received, dividend growth and a higher price per dollar of dividend, 1871 to 2025" code=code_parts mcp="Using Robert Shiller's US stock market data, what were the real price, the real dividend and the real total return price of the S&P Composite index in January 1871, December 1959 and December 2025, and how much did each of them grow per year between those months?" %}

**Of the roughly 7% a year that shares returned since 1871, the dividends and their growth gave about 6 percentage points.** The last percentage point came from a price that rose faster than the dividend, as investors paid more and more for each dollar of it. The model has no room for that part, because it assumes that this price stays the same.

Eugene Fama and Kenneth French found a similar gap in [The Equity Premium](https://ideas.repec.org/a/bla/jfinan/v57y2002i2p637-659.html){:target="_blank"}. For 1951 to 2000, dividend growth could explain only about a third of the extra return that investors really received from shares over short-term interest rates.

## A Small Change in Growth Moves the Value a Lot

The model divides by the difference between two rates, and that difference is small. It is easiest to see in the price per dollar of dividend, which is what a buyer pays for each dollar that the index pays out in a year, so a higher price means a lower dividend yield. At a required return of 7% and growth of 1.6%, both close to the long-run average, a dollar of dividend is worth about $19. Investors paid very different prices over the years, and the model can give each of them with the right growth rate:

{% capture code_multiple %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
price_per_dollar = shiller["Real Price"] / shiller["Real Dividend"]


def model(growth, required_return=0.07):
    return (1 + growth) / (required_return - growth)


# dividend growth from 0% to 5.8% a year
growth_rates = [rate / 1000 for rate in range(0, 60, 2)]
curves = pd.DataFrame(
    {f"{r:.0%} return": {g: model(g, r) for g in growth_rates} for r in (0.06, 0.07, 0.08)}
)
curves = curves.where(curves <= 120)

one_point_more = model(0.026) / model(0.016) - 1
half_a_point_more = model(0.063) / model(0.058) - 1
half_a_point_less = model(0.053) / model(0.058) - 1
```
{% endcapture %}
{% include ft-chart.html id="ggm-multiple" src="/assets/data/article-charts.json" label="Price of US shares per dollar of dividend from 1871 to 2025, and the value per dollar of dividend in the Gordon growth model at different growth rates" code=code_multiple mcp="Using Robert Shiller's US stock market data, what were the price and the dividend of the S&P Composite index in June 1932, July 1982, August 2000 and December 2025, and what is the price divided by the dividend in each of those months?" %}

**One percentage point more growth, 2.6% instead of 1.6%, raises the value by about a quarter.** Both are reasonable guesses for a period of several decades, so the model leaves a wide range even for someone who agrees on the method.

The range gets wider as the price goes up, because the return and the growth rate are then close together. Around the price of December 2025, half a percentage point more growth raises the value by almost three quarters. This is also why a small change in interest rates or in confidence can move expensive shares so much, without anyone having to be irrational.

## The Price of 2025 Needs Faster Growth Than Ever Seen

The other way to use the model is to take the price as given and ask how fast dividends must grow, forever, for that price to make sense at a required return of 7%. I call that the growth in the price, and the obvious check is whether dividends ever grew that fast:

{% capture code_implied %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
price, dividend = shiller["Real Price"], shiller["Real Dividend"]

# the growth at which the model gives exactly the market price
required_return = 0.07
in_the_price = (required_return * price - dividend) / (price + dividend)

past_30_years = (dividend / dividend.shift(360)) ** (1 / 30) - 1
next_20_years = (dividend.shift(-240) / dividend) ** (1 / 20) - 1

pairs = pd.DataFrame({"In the price": in_the_price, "Followed": next_20_years}).dropna()
fifths = pairs.groupby(pd.qcut(pairs["In the price"], 5, labels=False)).mean()
fell_short = (pairs["Followed"] < pairs["In the price"]).mean()
```
{% endcapture %}
{% include ft-chart.html id="ggm-implied" src="/assets/data/article-charts.json" label="Dividend growth that the price of US shares needs at a required return of 7%, against the growth of the past 30 years and of the next 20 years, 1871 to 2025" code=code_implied mcp="Using Robert Shiller's US stock market data, what were the real price and the real dividend of the S&P Composite index in December 1999, May 1995, May 2025 and December 2025, and what growth per year in the real dividend does that give from May 1995 to May 2025?" %}

**In December 2025 the price needed dividend growth of almost 6% a year forever, while the best 30 years on record had about 3.4%.** In June 1932 it was the opposite, as the price only made sense with a dividend that shrinks every year.

Robert Barsky and Bradford De Long argued in [Why Does the Stock Market Fluctuate?](https://ideas.repec.org/a/oup/qjecon/v108y1993i2p291-311..html){:target="_blank"} that such swings are roughly what you would expect from investors who have to estimate the growth rate from past dividends. A few good decades raise the estimate, and through the formula the price goes up by more than the dividend did.

Prices did point a little in the right direction. When they assumed the most growth, dividends grew faster over the next 20 years than when they assumed the least, but only about half as fast as the price had needed. When the expected growth doesn't come, the return is lower, which fits with [what the dividend yield said about the next ten years](/articles/dividend-yield-predict-returns).

A note of caution is due here, because none of this proves that shares were too expensive at the end of 2025. An investor who is satisfied with a lower return than 7%, or who counts buybacks next to the dividend, needs less growth.

## Between Companies the Price Did Point the Right Way

The model was meant for companies, so I ask the same question for 27 large ones, this time with figures before inflation. These are the members of the Dow Jones Industrial Average at the end of 2015, without three that were broken up, and here the required return is 8%. With the ten years that followed, I can check whether the companies whose price needed the most growth really delivered it:

{% capture code_companies %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

# the Dow at the end of 2015, without DD, GE and UTX
tickers = [
    "AAPL", "AXP", "BA", "CAT", "CSCO", "CVX", "DIS", "GS", "HD", "IBM", "INTC", "JNJ", "JPM", "KO",
    "MCD", "MMM", "MRK", "MSFT", "NKE", "PFE", "PG", "TRV", "UNH", "V", "VZ", "WMT", "XOM",
]
toolkit = Toolkit(
    tickers, api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2014-12-31", end_date="2025-12-31", benchmark_ticker=None,
)

daily = toolkit.get_historical_data(period="daily")
dividends = daily["Dividends"][tickers].fillna(0).groupby(daily.index.year).sum()
prices = daily["Close"][tickers].groupby(daily.index.year).last()

# a required return of 8% a year, before inflation
price, dividend = prices.loc[2015], dividends.loc[2015]
table = pd.DataFrame({
    "In the price": (0.08 * price - dividend) / (price + dividend),
    "Followed": (dividends.loc[2025] / dividend) ** (1 / 10) - 1,
}).sort_values("In the price")

least, most = table.iloc[:13].median(), table.iloc[14:].median()
rank_correlation = table.corr("spearman")
```
{% endcapture %}
{% include ft-chart.html id="ggm-companies" src="/assets/data/article-charts.json" label="Dividend growth in the price of 27 large US companies at the end of 2015 and the growth of their dividend to 2025" code=code_companies mcp="What were the closing price at the end of 2015 and the dividends paid in 2015 and in 2025 of Verizon, Coca-Cola, JPMorgan Chase, Visa and Boeing?" %}

**The companies whose price needed the most growth raised their dividend about twice as fast over the next ten years as those whose price needed the least.** Investors had a fair idea of which companies would grow, and the link is too strong to be chance, although it comes from a single decade.

However, the model assumes that the growth goes on 'forever'. Intel and Boeing were both in the middle of the list, and in 2025 neither of them paid a dividend.

Next to that, the fastest growers can't go into the formula at all. Visa raised its dividend by more than 17% a year, and as soon as the growth rate is higher than the required return, the value becomes infinite. Analysts therefore use separate years for the fast growth and apply the Gordon formula only after it.

## Since 1960 the Forecast Was Too Low

With the dividend yield and the growth of the dividend up to then, the model also gives a forecast of the return. I make one for every month and compare it with what shares returned in the 20 years that followed. The formula was published in 1956, so the starting months from 1960 are a test on years that Gordon and Shapiro couldn't have seen:

{% capture code_forecast %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8)

shiller = economics.get_shiller_stock_market_data().astype(float)
price, dividend = shiller["Real Price"], shiller["Real Dividend"]
wealth = shiller["Real Total Return Price"]

years = pd.Series(range(len(shiller)), index=shiller.index) / 12

# only what was known in that month: the growth since 1871 and the yield
growth = (dividend / dividend.iloc[0]) ** (1 / years) - 1
table = pd.DataFrame({
    "Model": dividend * (1 + growth) / price + growth,
    "Plain average": (wealth / wealth.iloc[0]) ** (1 / years) - 1,
    "Followed": (wealth.shift(-240) / wealth) ** (1 / 20) - 1,
}).loc["1901-01":].dropna()

before, after = table.loc[:"1959-12"].mean(), table.loc["1960-01":].mean()
average_miss = table[["Model", "Plain average"]].sub(table["Followed"], axis=0).abs().mean()
```
{% endcapture %}
{% include ft-chart.html id="ggm-forecast" src="/assets/data/article-charts.json" label="Forecast of the Gordon growth model for the return on US shares over the next 20 years against the return that followed, 1901 to 2005" code=code_forecast mcp="Using Robert Shiller's US stock market data, what were the real price, the real dividend and the real total return price of the S&P Composite index in January 1871, July 1982, July 2002, December 2005 and December 2025?" %}

**For 20-year periods starting from 1960 the forecast was almost two percentage points a year below what shares really returned.** Most of that gap is the third part from the first section: investors kept paying more for each dollar of dividend, and the model has that at zero.

Single forecasts were much further off than this average, and from 1960 the model did no better than simply taking the average return since 1871. In December 2005, for example, it gave 3% a year and shares returned about 8%.

## The 7% Already Contains the Rise in Prices

The first trap is the required return. I used 7% because that is what shares returned, but part of that came from the rise in prices that the model leaves out. With the 6% that dividends and their growth delivered, the price of December 2025 needs about a percentage point less growth, which is still above anything on record.

The second is that companies also pay their shareholders by buying back shares. With [net share retirement included](/articles/buyback-yield-history), which means the shares that companies retired, through buybacks or takeovers paid in cash, minus the new shares they sold, the payout at the end of 2025 was about half as large again as the dividend alone. Put into the formula, that lowers the growth needed by only half a percentage point. The growth then also has to be that of all payouts together, which is harder to reach than growth per share.

The third is mixing figures with and without inflation. A required return of 7% after inflation with dividend growth that includes inflation makes every share look cheap. With inflation of 2.5% the mistake almost doubles the value of a dollar of dividend, from $19 to about $36.

## What This Means for a Terminal Value

Most valuations forecast a few years one by one and put all the years after that into one Gordon formula. This so-called terminal value is often a large share of the total. I would show it as a range and write down the required return minus growth behind it, because most of the result depends on it. Dividend growth of 3% or more after inflation is what the American index managed in fewer than one in ten periods of 30 years, so a terminal growth rate at that level needs a good explanation.

For the market as a whole I find the model more useful when used backwards, to see what a price assumes. A buyer at $88 per dollar of dividend should expect fast growth of the dividend, or a lower return than in the past. With the dividend growth since 1871 the formula gives a return of almost 3% a year after inflation from December 2025. Since 1960 the same calculation was almost two percentage points too low on average, so I would read it as a cautious estimate.

What would change the picture is dividend growth. From 1995 to 2025 it was about twice the long-run rate, and [a larger share of profits in the economy](/articles/earnings-growth-vs-gdp-growth) helped with that. If growth stays that high even when the share of profits stops rising, the old average is too low to use.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly from January 1871 to December 2025, with the price, dividends and total return of the S&P Composite after consumer prices. Prices and dividends of the companies are from FinancialModelingPrep, to 31 December 2025.

**How the series is built:** the price is the average of the daily closes in a month, and the dividend is that of the past twelve months. The total return has the dividends reinvested.

**What I did to it:** the growth in the price is the rate at which the formula gives exactly the market price. Growth rates are compounded between the first and the last month. For companies the price is that of the last trading day of 2015, and the dividends are added up per calendar year by ex-dividend date.

**Limits:** the 20-year periods overlap, so the 1,260 forecasts hold about six that stand on their own, and those from 1960 only about three. The companies are successful American ones over one decade. Their ranking by growth in the price and by growth that followed has a rank correlation of 0.52 over 27 companies, with Intel and Boeing at the bottom. Taxes and costs are left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has Shiller's data in its [Economics module](/projects/financetoolkit/docs/economics) and the Gordon growth model for single companies in its [Models module](/projects/financetoolkit/docs/models). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Myron Gordon and Eli Shapiro, [Capital Equipment Analysis: The Required Rate of Profit](https://ideas.repec.org/a/inm/ormnsc/v3y1956i1p102-110.html){:target="_blank"} (Management Science, 1956). Robert Barsky and Bradford De Long, [Why Does the Stock Market Fluctuate?](https://ideas.repec.org/a/oup/qjecon/v108y1993i2p291-311..html){:target="_blank"} (Quarterly Journal of Economics, 1993). Eugene Fama and Kenneth French, [The Equity Premium](https://ideas.repec.org/a/bla/jfinan/v57y2002i2p637-659.html){:target="_blank"} (Journal of Finance, 2002).

{% include ft-charts-script.html %}
