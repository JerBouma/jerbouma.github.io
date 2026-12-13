---
title: "The Fed Model Tested: Earnings Yield Against Bond Yield"
seo_title: "Fed Model Valuation: Earnings Yield vs Bond Yield Since 1871"
date: 2027-04-08 15:00:00 +0200
last_modified_at: 2027-04-08
permalink: /articles/fed-model-valuation
excerpt: "From 1960 to 2015 the gap between the earnings yield of US shares and the 10-year bond yield explained 0.6% of the variation in the return of the next ten years. The earnings yield on its own explained 14.9%."
description: "The Fed model tested on US data from 1871 to 2025: the gap between earnings yield and bond yield explained 0.6% of ten-year returns, the earnings yield alone 14.9%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Comparing what shares earn with what bonds pay looks like common sense, and it tracked the market for four decades. As a forecast of what shares would return, it added nothing to the earnings yield alone."
key_points:
  - "From 1960 to 1997 the earnings yield of US shares and the 10-year bond yield had a correlation of 0.70, against 0.06 from 1871 to 1959 and -0.23 from 1998 to 2025."
  - "For starting months from 1960 to 2015 the Fed model gap explained 0.6% of the variation in the return of the next ten years after inflation, and the earnings yield on its own 14.9%."
  - "From July 1997 to December 2015 the gap explained 56.1%, but those 222 months hold less than two separate decades, most of them a long fall in bond yields."
cover:
  image: /assets/images/articles/fed-model-valuation/cover.jpg
  alt: "Painting of a woman in a blue jacket and white headscarf standing at a table by a window, holding a small empty balance in her right hand, with pearls and gold on the table."
  credit: "Woman Holding a Balance, Johannes Vermeer, about 1664, public domain (National Gallery of Art, Washington, via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Johannes_Vermeer_-_Woman_Holding_a_Balance_-_Google_Art_Project.jpg"
  position: "50% 45%"
  creator: "Johannes Vermeer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In September 1981 the 10-year US Treasury yield reached 15.3%, the highest in data that starts in 1871, while US shares earned 12.9% of their price. By the Fed model that made shares 2.4 percentage points dearer than bonds, and over the next ten years they returned 12.6% a year after inflation.

Does the gap between the earnings yield of shares and the bond yield say what shares will return? For starting months from 1960 to 2015 it explained 0.6% of the variation in the return of the next ten years, against 14.9% for the earnings yield on its own. The comparison sits behind many arguments that low interest rates justify high prices, so it matters which half of it carries the information.

Theory says that lower interest rates make future earnings worth more, and that buying at a lower price for the same earnings gives a higher return later. Nothing here contradicts either. The test is narrower: does subtracting the bond yield improve the forecast of what shares return after inflation? It doesn't cover whether shares then did better than bonds. I use Robert Shiller's monthly US stock market data from January 1871 to December 2025.

## The Two Yields Moved Together From 1960 to 1997

The model takes its name from a Federal Reserve report. In its [Monetary Policy Report to the Congress of July 22, 1997](https://www.federalreserve.gov/boarddocs/hh/1997/july/reportsection2.htm){:target="_blank"} the Board of Governors showed a chart of the ratio of S&P 500 prices to the earnings analysts expected for the next twelve months, and wrote that "changes in this ratio have often been inversely related to changes in long-term Treasury yields". In July 1997 the 10-year yield exceeded the earnings-to-price ratio "by the largest amount since 1991". The Fed never presented it as a model, but strategists picked it up, and the version that spread compares the earnings yield, earnings over price, with the 10-year yield: shares are cheap when the earnings yield is higher and dear when it is lower.

I use trailing earnings, the past twelve months, because analysts' forecasts don't go back to 1871. The two yields, the gap between them and their correlation over rolling ten-year windows:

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

**From 1960 to 1997 the two yields had a correlation of 0.70, against 0.06 from 1871 to 1959 and -0.23 from 1998 to 2025.** In the ten years to October 1990 it reached 0.92. So the Fed wrote down the relationship near the end of the one stretch of history in which it held.

Next to that, the level of the gap moved. From 1871 to 1959 shares earned 4.5 percentage points more than bonds paid, on average. From 1960 to 2025 the difference averaged 0.3 points. A rule that called shares fair at a gap of zero would have called them cheap in almost every month of the first 89 years.

## The Gap Explained 0.6% of the Next Ten Years

A valuation measure earns its place by what it says about later returns. I set each measure against the return per year of the next ten years, with dividends reinvested and after consumer prices, and use R-squared, the share of the variation in that return a straight line through the measure explains. The four measures for starting months from 1960 to 2015, with the full history from 1881 in the other tab:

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

**For starting months from 1960 to 2015 the Fed model gap explained 0.6% of the variation in the return of the next ten years, and the earnings yield on its own 14.9%.** What the gap explained could simply be chance, while the link with the earnings yield is too strong for that. Over the full history from 1881 the gap did better, at 11.0%, and still explained half as much as the earnings yield, at 21.8%.

The reason is in the third bar. From 1960 to 2015 a high bond yield tended to come before a high return on shares, and the bond yield alone explained 9.7%. A high earnings yield came before high returns as well, so when the Fed model subtracts one from the other, the two largely cancel out. The bond yield also had nothing to add: over 1881 to 2015, once the earnings yield is known, its effect on the next ten years was close to zero.

Clifford Asness reached the same result in [Fight the Fed Model](https://www.aqr.com/Insights/Research/Journal-Article/Fight-the-Fed-Model){:target="_blank"} (Journal of Portfolio Management, 2003). His summary was that the model "has no power to forecast long-term real stock returns", while "the market's unadjusted P/E alone" had been very effective.

## The Dearest Fifth by the Fed Model Returned 7.0% a Year

R-squared is hard to use in a return assumption, so the next view sorts the 672 starting months from 1960 to 2015 into five groups of equal size, once by the gap and once by the earnings yield. The average return of the next ten years per group:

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

**The fifth of months the Fed model called dearest returned 7.0% a year after inflation over the next ten years, twice the 3.3% of the middle fifth.** The gap did pick out the best starting months: its cheapest fifth returned 9.4% a year without a losing decade. But the two fifths it called dearest came next, ahead of the two in between.

The earnings yield separated cheap from dear more clearly. Its three lowest fifths returned between 3.4% and 5.2% a year and its two highest 8.7% and 9.5%. The highest fifth had no losing decade in 135 months.

September 1981 and December 1999 show where the gap went wrong. In both months it gave the same signal, shares more than 2 points dearer than bonds. After September 1981 shares returned 12.6% a year, after December 1999 they lost 3.2% a year. The earnings yield told the two apart, at 12.9% in 1981 and 3.4% in 1999. The gap made them look alike because the bond yield was 15.3% in the first month and 6.3% in the second.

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

**From 1960 to 2025 the earnings yield had a correlation of 0.76 with inflation over the past twelve months.** Inflation peaked at 14.8% in March 1980, the earnings yield at 14.7% a month later and the bond yield at 15.3% in September 1981. The bond yield followed the inflation of the past ten years even more closely, with a correlation of 0.89.

Franco Modigliani and Richard Cohn saw the error in this at the top of that inflation, in [Inflation, Rational Valuation and the Market](https://doi.org/10.2469/faj.v35.n2.24){:target="_blank"} (Financial Analysts Journal, 1979). A bond pays a fixed coupon, so its yield has to cover inflation. A company's earnings rise with the prices it charges, so the earnings yield is closer to a real yield. Investors who discount earnings at a nominal rate push share prices too low when inflation is high and too high when it is low. Tying the earnings yield to the nominal bond yield, as the Fed model does, builds that mistake in.

Take inflation out of the bond yield and the comparison works better. With the average inflation of the past ten years taken off, the gap explained 25.4% of the next ten years from 1960 to 2015, against 14.9% for the earnings yield alone. Past inflation is a rough stand-in for the inflation investors expected, so I would only read this as a direction.

## After 1997 the Gap Worked, on Less Than Two Decades

The sensitivity check splits the history at July 1997, the month of the Fed's report. If the gap carried information, it should show in the years after the idea spread. The share of the next ten years explained by the earnings yield and by the gap in three periods, on trailing earnings and on the ten-year average of earnings behind CAPE:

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

**From July 1997 to December 2015 the gap explained 56.1% of the next ten years, against 19.6% for the earnings yield, while from 1960 to 1996 it explained 7.0%.** That is the first trap. The 222 months after the report hold less than two separate decades, and most of them were one long fall in bond yields, from 6.2% in July 1997 to 1.5% in July 2012. In that month the gap was 4.9 points, and shares returned 10.4% a year over the next ten. Any measure that subtracts the bond yield was bound to look good over a stretch like that.

The second trap is the earnings. In March 2009 trailing earnings had collapsed with the write-offs of the banking crisis, the earnings yield was 0.9%, and the gap said shares were 1.9 points dearer than bonds. They returned 14.3% a year over the next ten years. The ten-year average of earnings smooths that out, and on it the long-run result is the same: from 1881 to 2015 the CAPE earnings yield explained 26.3% and the gap on it 16.4%, and from 1960 to 1996 the gap explained 3.4%.

Before 1960 the gap matched the earnings yield, 30.2% against 27.4%, because the bond yield moved little in those years. The gap only beat the earnings yield in the two periods when bond yields barely moved or fell for years.

## What This Means for a Stocks-Against-Bonds Comparison

The Fed model described the market from 1960 to 1997, when inflation pushed both yields up and then down. As a forecast of share returns it added nothing that the earnings yield didn't already give: from 1960 to 2015 the gap explained 0.6% of the next ten years against 14.9%. Low interest rates can explain why prices are high. On this data, shares bought at a high price still tended to return less afterwards, so a low nominal bond yield is not a reason to expect more from a low earnings yield.

Where a comparison with bonds is needed, in a strategic asset mix or an equity risk premium, the data points to a real bond yield. The version with ten years of past inflation taken off explained 25.4% from 1960 to 2015. The inflation-linked Treasury yield, which exists from 1997, and the excess CAPE yield do the same job with less guesswork about expected inflation.

The years after 1997 are a warning for any test like this one, because a single long fall in rates made the gap look like the best measure in the data. In December 2025, where this data ends, the earnings yield was 3.4% and the bond yield 4.1%, a gap of -0.7 points. The series to watch are the earnings yield on its own, the real bond yield and the ten-year correlation of the two yields. That correlation was below zero for most of the time from 2006 to 2019 and stood at 0.1 in December 2025, far from the 0.92 of 1990.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the price, earnings and dividends of the S&P Composite index, the consumer price index, the long-term interest rate, the real total return price and CAPE.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month and earnings are those of the past twelve months. The long-term interest rate is the 10-year Treasury yield from 1953 and long-term government bond yields before that.

**What I did to it:** the earnings yield is earnings over price, and the Fed model gap is the earnings yield minus the bond yield. The return of the next ten years is the growth per year of the real total return price over the 120 months after each month, for starting months up to December 2015. R-squared comes from a straight line of that return on each measure. The gap with a real bond yield takes the average inflation of the past ten years off the bond yield. The regressions use Newey-West standard errors with 120 lags, because the decades overlap. The fifths are five groups of 134 or 135 starting months each, from 1960 to 2015.

**Limits:** the Fed's report used analysts' forecasts of earnings for the next twelve months, which this data doesn't have. Trailing earnings fall harder in recessions, as in 2009. The months overlap, so 672 starting months from 1960 to 2015 hold fewer than six separate decades. Past inflation is a rough proxy for expected inflation. The return of bonds over the same ten years is not part of the test. The data covers one country, and no costs or taxes are taken off.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset and calculates the equity-bond yield gap directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Clifford Asness, [Fight the Fed Model](https://www.aqr.com/Insights/Research/Journal-Article/Fight-the-Fed-Model){:target="_blank"} (Journal of Portfolio Management, 2003). Franco Modigliani and Richard Cohn, [Inflation, Rational Valuation and the Market](https://doi.org/10.2469/faj.v35.n2.24){:target="_blank"} (Financial Analysts Journal, 1979). John Campbell and Robert Shiller, [Valuation Ratios and the Long-Run Stock Market Outlook](http://www.econ.yale.edu/~shiller/online/jpmalt.pdf){:target="_blank"} (Journal of Portfolio Management, 1998).

{% include ft-charts-script.html %}
