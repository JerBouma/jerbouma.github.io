---
title: "The Gordon Growth Model Tested on 155 Years of Prices"
seo_title: "Gordon Growth Model Test: US Stocks Since 1871"
date: 2027-11-25 15:00:00 +0100
last_modified_at: 2027-11-25
permalink: /articles/gordon-growth-model-test
excerpt: "Dividends and their growth explain 6.0% of the 7.1% a year that US shares returned after inflation from 1871 to 2025. For a single moment the model is far less certain: the price of December 2025 fits with dividend growth of 5.8% a year forever, or with a lower return than in the past."
description: "Gordon growth model test on US stocks from 1871 to 2025: dividends and their growth explain 6.0% of the 7.1% a year, and what growth the price assumes."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "A share is worth the dividends it will pay, and one short formula turns that idea into a price. It describes a century and a half very well, as long as nobody asks it for the value on one particular day."
key_points:
  - "From 1871 to 2025 US shares returned 7.1% a year after inflation, and dividends and their growth account for 6.0% of it."
  - "At a required return of 7% the price of December 2025 needs real dividend growth of 5.8% a year forever. The best 30 years on record had 3.4%."
  - "As a forecast for the next 20 years the model was 0.2 points a year too low on average for starts from 1901 to 1959, and 1.8 points too low from 1960 to 2005."
cover:
  image: /assets/images/articles/gordon-growth-model-test/cover.jpg
  alt: "Painting of a woman in a white cap milking a brown and white cow in a dark barn, with a second cow, wooden tubs and a ladder around them."
  credit: "Gerard ter Borch, A Maid Milking a Cow in a Barn, about 1652 to 1654, J. Paul Getty Museum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Gerard_ter_Borch_(Dutch_-_A_Maid_Milking_a_Cow_in_a_Barn_-_Google_Art_Project.jpg"
  position: "50% 55%"
  creator: "Gerard ter Borch"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In June 1932 an investor paid $7 for every dollar of dividend on the American stock index. In December 2025 it was $88.

Both prices can be right according to the Gordon growth model, if the buyers of 2025 expect much faster dividend growth or accept a much lower return than those of 1932. Over the long run the model does well. Dividends and their growth account for 6.0% of the 7.1% a year that US shares returned after inflation from 1871 to 2025. For the value at one moment it is far less useful, because the answer depends on two numbers that nobody knows.

The idea behind it is that a share is worth all the cash it will ever pay, discounted to its value at the moment of buying, and I take that as given. What I test is the shortcut in which dividends grow at the same rate forever. It matters because the same formula sits in the last step of nearly every discounted cash flow valuation. I use Robert Shiller's US stock market data from 1871 to 2025 and the dividends of 27 large companies.

## Two Parts of the Model Explain 6.0% of the 7.1%

John Burr Williams wrote in 1938 that a share gets its value from its dividends, and he [made the point with a rhyme](https://rpc.cfainstitute.org/blogs/enterprising-investor/2012/dividend-investing-and-the-lasting-influence-of-john-burr-williams-the-theory-of-investment-value){:target="_blank"} that starts with "a cow for her milk". The short formula carries the name of Myron Gordon, who published it with Eli Shapiro in [Capital Equipment Analysis: The Required Rate of Profit](https://ideas.repec.org/a/inm/ormnsc/v3y1956i1p102-110.html){:target="_blank"} in 1956. The value is next year's dividend divided by the required return minus the growth rate.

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

**The dividends received gave 4.3% a year and their growth 1.6%, which compounds to 6.0%.** The other 1.1% came from a price that rose faster than the dividend. The model has no room for that part, because it assumes that the price per dollar of dividend stays the same.

That third part was larger after 1959, at 1.5% a year against 0.7% before. Eugene Fama and Kenneth French found something similar in [The Equity Premium](https://ideas.repec.org/a/bla/jfinan/v57y2002i2p637-659.html){:target="_blank"}. For 1951 to 2000 they estimated the equity premium, the return on shares above short-term interest rates, from the growth of dividends and got 2.55% a year. The average that investors really received was 7.43%.

## One Point of Growth Is Worth 24%, and Sometimes Far More

The model divides by the difference between two rates, and that difference is small. At a required return of 7% and growth of 1.6%, both after inflation and both close to the long-run average, a dollar of dividend is worth about $19. The price that investors really paid, and in the second tab the value in the model at other rates:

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

**With growth of 2.6% instead of 1.6% the value goes up by 24%.** Both are reasonable guesses for a period of several decades, so the model leaves a wide range even for someone who agrees on the method.

The range gets wider as the price goes up. The price of December 2025 fits with a growth rate of 5.8%. Half a point more growth raises the value by 72% from there, and half a point less lowers it by 30%. This is also why a small change in interest rates or in confidence can move expensive shares so much, without anyone having to be irrational. The price was around $20 on average up to 1959 and $55 from 1990 to 2025.

## At a 7% Return the Price of 2025 Needs Growth Not Seen Before

The other way to use the model is to take the price as given and ask which growth rate it needs. For a required return of 7% a year after inflation, next to the growth that shareholders had seen over the past 30 years:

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

**In December 2025 the price needed dividend growth of 5.8% a year forever, while the best 30 years on record had 3.4%.** With a required return of 6% it needs 4.8%, which is still more than any period of 30 years has shown. In June 1932 it was the opposite, as the price only made sense with a dividend that shrinks by 6% every year.

Robert Barsky and Bradford De Long argued in [Why Does the Stock Market Fluctuate?](https://ideas.repec.org/a/oup/qjecon/v108y1993i2p291-311..html){:target="_blank"} that such swings are roughly what you would expect from investors who have to estimate the growth rate from past dividends. A few good decades raise the estimate, and through the formula the price goes up by more than the dividend did.

Only a small part of the expected growth arrived. After the fifth of months with the most growth in the price, 4.5% a year, the dividend grew 2.1% a year over the next 20 years. After the fifth with the least, 0.1%, it grew 1.2%. Prices therefore had some idea of where growth would be higher, but only from 1960 onwards, and they expected far too much of it. Growth that stays away has to come out of the return, which fits with [what the dividend yield said about the next ten years](/articles/dividend-yield-predict-returns).

A note of caution is due here, because none of this proves that shares were too expensive at the end of 2025. An investor who is satisfied with a lower return than 7%, or who counts buybacks next to the dividend, needs less growth.

## Between Companies the Price Did Point the Right Way

The model was meant for companies, so I ask the same question for 27 large ones. These are the members of the Dow Jones Industrial Average at the end of 2015, without three that were broken up. The growth in their price at that moment, and what the dividend did in the next ten years:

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

**The 13 companies with the most growth in the price raised their dividend by 10.7% a year in the median case, and the 13 with the least by 4.8%.** Verizon, with a yield of 4.8%, raised its dividend by 2.1% a year. Visa yielded 0.6% and got to 17.2%. Investors had a fair idea of which companies would grow, and the link is too strong to be chance, although it comes from a single decade.

However, the model assumes that the growth goes on 'forever'. Intel and Boeing were both in the middle of the list, and in 2025 neither of them paid a dividend.

Next to that, growth like Visa's can't go into the formula at all. As soon as the growth rate is higher than the required return, the value becomes infinite. Analysts therefore use separate years for the fast growth and apply the Gordon formula only after it.

## From 1960 the Forecast Was 1.8 Points Too Low

With the yield and the growth of the dividend up to then, the model also gives a forecast of the return. I make one for every month and compare it with the 20 years that followed. The formula was published in 1956, so the starting months from 1960 are a test on years that Gordon and Shapiro couldn't have seen:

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

**For starts from 1901 to 1959 the model said 6.7% a year and 6.9% followed, and from 1960 to 2005 it said 4.5% where 6.3% followed.** Most of that gap is the third part from the first section. The price per dollar of dividend rose by 1.4% a year in the average period after 1960, while the model had it at zero.

Single forecasts were much further off than these averages. The average miss was 2.7 points a year, against 3.0 for someone who simply took the average return since 1871. From 1960 there was no difference between the two. In December 2005, for example, the model gave 3.0% a year and shares returned 8.2%.

## The 7% Already Contains the Rise in Prices

The first trap is the required return. I used 7% because that is what shares returned, but a part of that is the rise in prices that the model leaves out. With the 6.0% that dividends and their growth delivered, the price of December 2025 needs 4.8% growth instead of 5.8%. That is a point lower, and above the record either way.

The second is that companies also pay their shareholders by buying back shares. With [net share retirement included](/articles/buyback-yield-history) the payout at the end of 2025 was 1.6% of market value instead of 1.1%. Put into the formula that brings the 5.8% down to 5.3%, and this has to be the growth of all payouts together, which is harder to reach than growth per share. So buybacks only explain a small part of the 5.8%.

The third is mixing real and nominal. A required return of 7% after inflation with dividend growth that includes inflation makes every share look cheap. With inflation of 2.5% the mistake lifts the value from $19 to about $36.

## What This Means for a Terminal Value

In most valuations the years after the forecast are one Gordon formula, and it is often a large share of the total. I would show it as a range and write down the return minus growth behind it, because most of the result depends on it. Dividend growth of 3% or more after inflation is what the American index managed in fewer than one in ten periods of 30 years, so a terminal growth rate at that level needs a good explanation.

For the market as a whole I find the model more useful backwards, to see what a price assumes. A buyer at $88 per dollar of dividend should expect fast growth of the dividend, or a return below the 7.1% of the past. With the growth since 1871 the formula gives 2.8% a year after inflation from December 2025. The same calculation was too low by 1.8 points on average since 1960, so I would read it as a careful estimate.

What would change the picture is dividend growth. From 1995 to 2025 it was 3.3% a year, twice the long-run rate, and [a larger share of profits in the economy](/articles/earnings-growth-vs-gdp-growth) helped with that. If growth stays there without that help, the old average of 1.6% is too low to use.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly from January 1871 to December 2025, with the price, dividends and total return of the S&P Composite after consumer prices. Prices and dividends of the companies are from FinancialModelingPrep, to 31 December 2025.

**How the series is built:** the price is the average of the daily closes in a month, and the dividend is that of the past twelve months. The total return has the dividends reinvested.

**What I did to it:** the growth in the price is the rate at which the formula gives exactly the market price. Growth rates are compounded between the first and the last month. For companies the price is that of the last trading day of 2015, and the dividends are added up per calendar year by ex-dividend date.

**Limits:** the 20-year periods overlap, so the 1,260 forecasts hold about six that stand on their own, and those from 1960 only about three. The companies are successful American ones over one decade. Their ranking by growth in the price and by growth that followed has a rank correlation of 0.52 over 27 companies, with Intel and Boeing at the bottom. Taxes and costs are left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has Shiller's data in its [Economics module](/projects/financetoolkit/docs/economics) and the Gordon growth model for single companies in its [Models module](/projects/financetoolkit/docs/models). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Myron Gordon and Eli Shapiro, [Capital Equipment Analysis: The Required Rate of Profit](https://ideas.repec.org/a/inm/ormnsc/v3y1956i1p102-110.html){:target="_blank"} (Management Science, 1956). Robert Barsky and Bradford De Long, [Why Does the Stock Market Fluctuate?](https://ideas.repec.org/a/oup/qjecon/v108y1993i2p291-311..html){:target="_blank"} (Quarterly Journal of Economics, 1993). Eugene Fama and Kenneth French, [The Equity Premium](https://ideas.repec.org/a/bla/jfinan/v57y2002i2p637-659.html){:target="_blank"} (Journal of Finance, 2002).

{% include ft-charts-script.html %}
