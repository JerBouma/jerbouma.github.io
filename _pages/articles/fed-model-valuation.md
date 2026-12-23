---
title: "The Fed Model Tested: Earnings Yield Against Bond Yield"
seo_title: "Fed Model Valuation: Earnings Yield vs Bond Yield Since 1871"
date: 2028-03-14 15:00:00 +0100
last_modified_at: 2027-04-08
permalink: /articles/fed-model-valuation
excerpt: "Comparing the earnings yield of US shares with the bond yield, as the Fed model does, said almost nothing about what shares would return over the next ten years. The earnings yield on its own said far more."
description: "The Fed model tested on US data from 1871 to 2025: the gap between earnings yield and bond yield said almost nothing about the next ten years of returns, the earnings yield alone far more."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Comparing what shares earn with what bonds pay looks like common sense, and it tracked the market for four decades. As a forecast of what shares would return, it added nothing to the earnings yield alone."
key_points:
  - "The earnings yield of US shares and the bond yield moved together only from about 1960 to 1997, when inflation pushed both up and then down."
  - "As a forecast of the next ten years, the gap between the two yields said almost nothing, while the earnings yield on its own said far more: shares bought cheap on their earnings did better."
  - "After 1997 the gap looked like a good forecast, but that rests on one long fall in bond yields and fewer than two separate decades."
cover:
  image: /assets/images/articles/fed-model-valuation/cover.jpg
  alt: "Painting of a woman in a blue jacket and white headscarf standing at a table by a window, holding a small empty balance in her right hand, with pearls and gold on the table."
  credit: "Woman Holding a Balance, Johannes Vermeer, about 1664, public domain (National Gallery of Art, Washington, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Johannes_Vermeer_-_Woman_Holding_a_Balance_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Johannes Vermeer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In September 1981 the 10-year US Treasury yield reached 15.3%, the highest in data that starts in 1871. Shares offered a lot too, with earnings of 12.9% of their price. Yet the Fed model, which compares these two yields, still called shares dearer than bonds. Over the next ten years they returned more than 12% a year after inflation.

Does the gap between what shares earn and what bonds pay tell you what shares will return? On this data it hardly did. Since 1960 it explained almost none of the difference between good and bad ten-year returns, while the earnings yield on its own explained about a seventh of it. The comparison sits behind many arguments that low interest rates justify high share prices, so it matters which half of it carries the information.

Theory says that lower interest rates make future earnings worth more, and that buying at a lower price for the same earnings gives a higher return later. Nothing here contradicts either. The test is narrower: does subtracting the bond yield improve the forecast of what shares return after inflation? It doesn't cover whether shares went on to do better than bonds. I use Robert Shiller's monthly US stock market data from January 1871 to December 2025.

## The Two Yields Moved Together From 1960 to 1997

The model takes its name from a Federal Reserve report. In its [Monetary Policy Report to the Congress of July 22, 1997](https://www.federalreserve.gov/boarddocs/hh/1997/july/reportsection2.htm){:target="_blank"} the Board of Governors compared share prices with the earnings analysts expected, and wrote that "changes in this ratio have often been inversely related to changes in long-term Treasury yields". The Fed never presented it as a model, but strategists picked it up. The version that spread compares the earnings yield, a year's earnings divided by the share price, with the 10-year bond yield. Shares count as cheap when the earnings yield is the higher of the two and as dear when it is lower.

I use the earnings of the past twelve months, because analysts' forecasts don't go back to 1871. How closely the two yields moved is measured by their correlation, where 1 means they move in step and 0 means they have nothing to do with each other. Over a century and a half the two yields went quite different ways:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# the Fed model gap (economics.get_equity_bond_yield_gap() gives it rounded to four decimals)
earnings_yield = shiller["Earnings"] / shiller["Price"]
bond_yield = shiller["Long Interest Rate"]
gap = earnings_yield - bond_yield

# the correlation of the two yields per period and over the past ten years
periods = {"1871 to 1959": ("1871-01", "1959-12"), "1960 to 1997": ("1960-01", "1997-12"), "1998 to 2025": ("1998-01", "2025-12")}
correlation = {label: earnings_yield.loc[start:end].corr(bond_yield.loc[start:end]) for label, (start, end) in periods.items()}
rolling_correlation = earnings_yield.rolling(120).corr(bond_yield)

# the average gap before and after 1960
average_gap = {"1871 to 1959": gap.loc["1871-01":"1959-12"].mean(), "1960 to 2025": gap.loc["1960-01":"2025-12"].mean()}
```
{% endcapture %}
{% include ft-chart.html id="fm-yields" src="/assets/data/article-charts.json" label="Earnings yield of the S&P Composite index and the 10-year US bond yield from 1871 to 2025, the gap between them and their ten-year rolling correlation" code=code_yields mcp="Using Robert Shiller's US stock market data, what were the earnings yield of the S&P Composite index, the 10-year bond yield and the equity-bond yield gap in September 1981, July 1997, December 1999 and July 2012?" %}

**The two yields moved closely together only from about 1960 to 1997, hardly at all before that and slightly the other way after it.** So the Fed wrote the relationship down near the end of the one stretch of history in which it held.

Next to that, the gap itself was far from zero for a long time. Before 1960 shares earned about 4.5 percentage points more than bonds paid, on average. A rule that called shares fair at a gap of zero would have called them cheap in almost every month of those years.

## The Gap Said Almost Nothing About the Next Ten Years

A valuation measure earns its place by what it says about later returns. So for every month I took the return per year over the next ten years, with dividends reinvested and after inflation. Then I asked how much of the difference between good and bad decades each measure could account for. That share is called R-squared: 0% means the measure says nothing about the decade ahead and 100% that it explains it completely. For starting months from 1960 to 2015:

{% capture code_fit %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

earnings_yield = shiller["Earnings"] / shiller["Price"]
bond_yield = shiller["Long Interest Rate"]
cpi = shiller["Consumer Price Index"]
inflation_past_ten_years = (cpi / cpi.shift(120)) ** (1 / 10) - 1

# the return per year after inflation over the ten years after each month, with dividends reinvested
total_return = shiller["Real Total Return Price"]
next_ten_years = (total_return.shift(-120) / total_return) ** (1 / 10) - 1

measures = {
    "Earnings yield": earnings_yield,
    "Fed model gap": earnings_yield - bond_yield,
    "Bond yield": bond_yield,
    "Gap with a real bond yield": earnings_yield - (bond_yield - inflation_past_ten_years),
}


def r_squared(x, start, end):
    both = pd.concat([x, next_ten_years], axis=1).loc[start:end].dropna()
    return np.corrcoef(both.iloc[:, 0], both.iloc[:, 1])[0, 1] ** 2


fits = pd.DataFrame({
    "1960 to 2015": {name: r_squared(series, "1960-01", "2015-12") for name, series in measures.items()},
    "1881 to 2015": {name: r_squared(series, "1881-01", "2015-12") for name, series in measures.items()},
})

# both yields in one regression, with standard errors that allow for the overlapping months
both = pd.concat([earnings_yield, bond_yield, next_ten_years], axis=1, keys=["Earnings yield", "Bond yield", "Next ten years"]).loc["1881-01":"2015-12"].dropna()
regression = sm.OLS(both["Next ten years"], sm.add_constant(both[["Earnings yield", "Bond yield"]])).fit(cov_type="HAC", cov_kwds={"maxlags": 120})
coefficients, t_statistics = regression.params, regression.tvalues

# the same for each yield measure on its own from 1960
single_t_statistics = {}
for name, series in measures.items():
    sample = pd.concat([series, next_ten_years], axis=1, keys=["x", "y"]).loc["1960-01":"2015-12"].dropna()
    single_t_statistics[name] = sm.OLS(sample["y"], sm.add_constant(sample["x"])).fit(cov_type="HAC", cov_kwds={"maxlags": 120}).tvalues["x"]
```
{% endcapture %}
{% include ft-chart.html id="fm-fit" src="/assets/data/article-charts.json" label="Share of the variation in the return after inflation of the next ten years explained by the earnings yield, the Fed model gap, the bond yield and the gap with a real bond yield, starting months 1960 to 2015 and 1881 to 2015" code=code_fit mcp="Using Robert Shiller's US stock market data, what were the earnings yield, the 10-year bond yield and the real total return price of the S&P Composite index in September 1981 and September 1991, and in December 1999 and December 2009?" %}

**The Fed model gap accounted for less than 1% of the difference between good and bad decades, and the earnings yield on its own for about 15%.** What the gap explained could simply be chance, while the link with the earnings yield is too strong to be chance. Over the full history from 1881 the gap did better, but it still explained only half as much as the earnings yield.

The reason is that both halves of the gap pointed the same way. From 1960 to 2015 a high bond yield tended to come before good years for shares, and so did a high earnings yield. When the Fed model subtracts one from the other, the two largely cancel out. Once you know the earnings yield, the bond yield adds nothing: over the full history its effect on the next ten years was close to zero.

Clifford Asness reached the same result in [Fight the Fed Model](https://www.aqr.com/Insights/Research/Journal-Article/Fight-the-Fed-Model){:target="_blank"} (Journal of Portfolio Management, 2003). His summary was that the model "has no power to forecast long-term real stock returns", while "the market's unadjusted P/E alone" had been very effective.

## Shares the Fed Model Called Dear Still Did Well

An R-squared is hard to turn into an expected return. So I also sorted the starting months from 1960 to 2015 into five groups of equal size, from dear to cheap, once by the gap and once by the earnings yield, and took the average return of the next ten years in each group:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

earnings_yield = shiller["Earnings"] / shiller["Price"]
gap = earnings_yield - shiller["Long Interest Rate"]
total_return = shiller["Real Total Return Price"]
next_ten_years = (total_return.shift(-120) / total_return) ** (1 / 10) - 1

# five groups of starting months of equal size, sorted once by the gap and once by the earnings yield
months = pd.DataFrame({"Gap": gap, "Earnings yield": earnings_yield, "Next ten years": next_ten_years}).loc["1960-01":"2015-12"].dropna()
fifths = {}
for measure in ["Gap", "Earnings yield"]:
    groups = months.groupby(pd.qcut(months[measure], 5, labels=False))
    fifths[measure] = pd.DataFrame({
        "From": groups[measure].min(),
        "To": groups[measure].max(),
        "Average return": groups["Next ten years"].mean(),
        "Months with a loss": groups["Next ten years"].apply(lambda returns: int((returns < 0).sum())),
    })

# the same signal from the gap, and what followed
episodes = pd.DataFrame({"Earnings yield": earnings_yield, "Gap": gap, "Next ten years": next_ten_years}).loc[["1981-09", "1999-12"]]
```
{% endcapture %}
{% include ft-chart.html id="fm-fifths" src="/assets/data/article-charts.json" label="Average return per year after inflation of the S&P Composite index over the next ten years for five groups of months sorted by the Fed model gap and by the earnings yield, 1960 to 2015" code=code_fifths mcp="Using Robert Shiller's US stock market data, what were the earnings yield, the 10-year bond yield and the equity-bond yield gap of the S&P Composite index in December of every year from 1960 to 2015?" %}

**The two groups the Fed model called dearest went on to return about 7% a year after inflation, twice as much as the third and fourth groups.** Only its cheapest group did better, so its ranking said little about which starting months would turn out well. Sorted by the earnings yield the picture is much clearer: the two cheapest groups returned about 9% a year and the other three about 4%.

Two months show where the gap went wrong. In September 1981 and in December 1999, near the top of the dot-com bubble, it gave the same signal: shares a little dearer than bonds. After 1981 shares returned more than 12% a year over the next decade, and after 1999 they lost about 3% a year. The earnings yield told the two apart, high in 1981 and very low in 1999. The gap made them look alike only because the bond yield was so much higher in 1981.

## Inflation Moved Both Yields, but Only One Is Real

Why did the two yields move together from 1960 to 1997? Inflation rose into 1980 and fell after it, and both yields followed:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

cpi = shiller["Consumer Price Index"]
inflation = cpi / cpi.shift(12) - 1
inflation_past_ten_years = (cpi / cpi.shift(120)) ** (1 / 10) - 1
earnings_yield = shiller["Earnings"] / shiller["Price"]
bond_yield = shiller["Long Interest Rate"]

# the three series from 1960, and how closely the yields followed inflation
inflation_and_yields = shiller.assign(**{"Inflation": inflation, "Earnings yield": earnings_yield, "Bond yield": bond_yield})[["Inflation", "Earnings yield", "Bond yield"]].loc["1960-01":"2025-12"]
earnings_yield_and_inflation = earnings_yield.loc["1960-01":"2025-12"].corr(inflation.loc["1960-01":"2025-12"])
bond_yield_and_inflation = bond_yield.loc["1960-01":"2025-12"].corr(inflation_past_ten_years.loc["1960-01":"2025-12"])
peaks = inflation_and_yields.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="fm-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation, the earnings yield of the S&P Composite index and the 10-year US Treasury yield from 1960 to 2025" code=code_inflation mcp="Using Robert Shiller's US stock market data, what were the consumer price index, the earnings yield of the S&P Composite index and the 10-year bond yield in March 1980, April 1980 and September 1981, and what was the inflation over the twelve months to March 1980?" %}

**From 1960 to 2025 the earnings yield rose and fell with inflation, and the bond yield did so even more closely.** Inflation peaked at almost 15% in March 1980, and both yields reached their highest point within about a year and a half of it.

Franco Modigliani and Richard Cohn saw the error in this at the top of that inflation, in [Inflation, Rational Valuation and the Market](https://doi.org/10.2469/faj.v35.n2.24){:target="_blank"} (Financial Analysts Journal, 1979). A bond pays a fixed coupon, so its yield has to cover inflation. A company's earnings rise with the prices it charges, so the earnings yield is closer to a yield after inflation. Investors who compare it with a bond yield that includes inflation push share prices too low when inflation is high and too high when it is low. The Fed model builds that mistake in.

Take inflation out of the bond yield and the comparison works better. With the average inflation of the past ten years taken off the bond yield, the gap explained about a quarter of the difference between good and bad decades from 1960 to 2015, more than the earnings yield alone. Past inflation is only a rough stand-in for the inflation investors expected, so I would read this as a direction and no more.

## After 1997 the Gap Looked Good Because Bond Yields Fell

As a check I split the history at July 1997, the month of the Fed's report. If the gap carried information, it should show in the years after the idea spread:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

bond_yield = shiller["Long Interest Rate"]
earnings_yield = shiller["Earnings"] / shiller["Price"]
cape_earnings_yield = 1 / shiller["CAPE"]
total_return = shiller["Real Total Return Price"]
next_ten_years = (total_return.shift(-120) / total_return) ** (1 / 10) - 1


def r_squared(x, start, end):
    both = pd.concat([x, next_ten_years], axis=1).loc[start:end].dropna()
    return np.corrcoef(both.iloc[:, 0], both.iloc[:, 1])[0, 1] ** 2


# before and after the Fed's report of July 1997, on trailing earnings and on ten-year earnings
windows = {"1881 to 2015": ("1881-01", "2015-12"), "1881 to 1959": ("1881-01", "1959-12"), "1960 to 1996": ("1960-01", "1996-12"), "1997 to 2015": ("1997-07", "2015-12")}
check = pd.DataFrame({
    label: {
        "Earnings yield": r_squared(earnings_yield, start, end),
        "Fed model gap": r_squared(earnings_yield - bond_yield, start, end),
        "CAPE earnings yield": r_squared(cape_earnings_yield, start, end),
        "Gap on CAPE earnings": r_squared(cape_earnings_yield - bond_yield, start, end),
    }
    for label, (start, end) in windows.items()
}).T

# the months that drove the period after 1997
months = pd.DataFrame({"Earnings yield": earnings_yield, "Bond yield": bond_yield, "Gap": earnings_yield - bond_yield, "Next ten years": next_ten_years}).loc[["1997-07", "2009-03", "2012-07"]]
```
{% endcapture %}
{% include ft-chart.html id="fm-check" src="/assets/data/article-charts.json" label="Share of the variation in the return of the next ten years explained by the earnings yield and the Fed model gap for starting months 1881 to 1959, 1960 to 1996 and July 1997 to 2015, on trailing earnings and on CAPE earnings" code=code_check mcp="Using Robert Shiller's US stock market data, what were the earnings yield, the 10-year bond yield, the equity-bond yield gap and the CAPE of the S&P Composite index in July 1997, March 2009 and July 2012?" %}

**After 1997 the gap explained more than half of the difference between good and bad decades, far more than the earnings yield, but that rests on one long fall in bond yields.** The months after the report hold fewer than two separate decades, and for most of that stretch the 10-year yield was on its way down, reaching 1.5% in the summer of 2012. Any measure that subtracts the bond yield was bound to look good over a stretch like that. From 1960 to 1996 the gap explained very little, and before 1960, when the bond yield hardly moved, it did about as well as the earnings yield.

The earnings can mislead as well. In March 2009, in the middle of the financial crisis, the write-offs of the banks had wiped out most of the past year's earnings. The earnings yield fell below 1%, so the gap called shares dear, and over the next ten years they returned about 14% a year. The ten-year average of earnings behind CAPE, the cyclically adjusted price-to-earnings ratio, smooths out a year like that. With CAPE the long-run result is the same: its earnings yield explained more than the gap built on it.

## What This Means for a Stocks-Against-Bonds Comparison

The Fed model described the market from 1960 to 1997, when inflation pushed both yields up and then down. As a forecast of share returns it added nothing that the earnings yield didn't already give. Low interest rates can explain why share prices are high. On this data, though, shares bought at a high price still tended to return less afterwards, so a low bond yield is no reason to expect more from expensive shares.

Where a comparison with bonds is needed, for a long-term mix of shares and bonds or for an equity risk premium (the extra return expected from shares), the data points to a real bond yield, the yield after inflation. The inflation-linked Treasury yield, which exists from 1997, and the excess CAPE yield, the CAPE earnings yield minus the real bond yield, do that job with less guesswork about expected inflation.

The years after 1997 are a warning for any test like this one, because a single long fall in rates made the gap look like the best measure in the data. In December 2025, where this data ends, the earnings yield was 3.4% and the bond yield 4.1%, so by the Fed model shares were dear. The series to watch are the earnings yield on its own, the real bond yield and how closely the two yields move together, which at the end of 2025 was hardly at all.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the price, earnings and dividends of the S&P Composite index, the consumer price index, the long-term interest rate, the real total return price and CAPE.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month and earnings are those of the past twelve months. The long-term interest rate is the 10-year Treasury yield from 1953 and long-term government bond yields before that.

**What I did to it:** the earnings yield is earnings over price, and the Fed model gap is the earnings yield minus the bond yield. The return of the next ten years is the growth per year of the real total return price over the 120 months after each month, for starting months up to December 2015. R-squared comes from a straight line of that return on each measure. The gap with a real bond yield takes the average inflation of the past ten years off the bond yield. The regressions use Newey-West standard errors with 120 lags, because the decades overlap. The fifths are five groups of 134 or 135 starting months each, from 1960 to 2015.

**Limits:** the Fed's report used analysts' forecasts of earnings for the next twelve months, which this data doesn't have. Trailing earnings fall harder in recessions, as in 2009. The months overlap, so 672 starting months from 1960 to 2015 hold fewer than six separate decades. Past inflation is a rough proxy for expected inflation. The return of bonds over the same ten years is not part of the test. The data covers one country, and no costs or taxes are taken off.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset and calculates the equity-bond yield gap directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Clifford Asness, [Fight the Fed Model](https://www.aqr.com/Insights/Research/Journal-Article/Fight-the-Fed-Model){:target="_blank"} (Journal of Portfolio Management, 2003). Franco Modigliani and Richard Cohn, [Inflation, Rational Valuation and the Market](https://doi.org/10.2469/faj.v35.n2.24){:target="_blank"} (Financial Analysts Journal, 1979). John Campbell and Robert Shiller, [Valuation Ratios and the Long-Run Stock Market Outlook](http://www.econ.yale.edu/~shiller/online/jpmalt.pdf){:target="_blank"} (Journal of Portfolio Management, 1998).

{% include ft-charts-script.html %}
