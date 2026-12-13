---
title: "How Well the CAPE Ratio Predicted Ten-Year Returns"
seo_title: "CAPE Ratio Predictive Power: Ten-Year Returns Since 1881"
date: 2027-01-07 15:00:00 +0100
last_modified_at: 2027-01-07
permalink: /articles/cape-ratio-predictive-power
excerpt: "Between January 1881 and December 2015 the CAPE ratio explained 27% of the variation in the return of the next ten years. The cheapest fifth of months returned 10.8% a year after inflation and the dearest 3.5%."
description: "CAPE ratio predictive power, 1881 to 2025: it explained 27% of ten-year real returns, with 10.8% a year after a low CAPE and 3.5% after a high one."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "The cyclically adjusted price-to-earnings ratio is in most long-term return assumptions. Over 145 years it sorted good decades from poor ones, but a forecast made with the data of the time was no better than the average."
key_points:
  - "Between January 1881 and December 2015 CAPE explained 27% of the variation in the return of the next ten years, and 4% of the return of the next year."
  - "The cheapest fifth of months, with a CAPE of up to 11.1, returned 10.8% a year after inflation over the next ten years, and the dearest fifth, above 21.3, returned 3.5%."
  - "From 1988 a forecast from CAPE that used only the data of the time missed the ten-year return by 5.4 percentage points a year, against 4.2 for the plain average of earlier decades."
cover:
  image: /assets/images/articles/cape-ratio-predictive-power/cover.jpg
  alt: "Black-and-white photo of an office in 1939 with two women writing at desks and a man reading at a machine, and stock and bond tickers under glass domes with paper tape running onto the desk."
  credit: "Archie Lockhead's office force with stock and bond tickers, Harris & Ewing, 23 February 1939, public domain (Library of Congress, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Archie_Lockhead%27s_office_force_with_stock_%26_bond_tickers,_2-23-39_LCCN2016875089.jpg"
  position: "50% 40%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 1999 US shares cost 44.2 times their average earnings of the past ten years, the highest in data that starts in 1881. The average over that whole period is 17.7, and in the ten years after December 1999 shares lost 3.2% a year after inflation.

How well did this ratio predict the return of the next ten years? The textbook says that whoever pays a high price for earnings gets a lower return later, and over the long run the data agrees. The cheapest fifth of months was followed by 10.8% a year after inflation and the dearest by 3.5%, and between January 1881 and December 2015 the ratio explained 27% of the variation in that return. That makes it one of the few inputs a strategic asset mix or a pension contribution has for the return on shares over a decade.

But from 1988 a forecast that used only what was known at the time did worse than the plain average of earlier decades. So the price you pay still matters, while putting a number on the next decade with CAPE is a lot harder. This is a test of one ratio on one market, the US. I use Robert Shiller's monthly US stock market data from January 1871 to December 2025.

## CAPE Explained 27% of the Next Ten Years

The idea goes back to Security Analysis (1934), in which Benjamin Graham and David Dodd advised to value a share on its average earnings of "not less than five years, preferably seven or ten years", because the earnings of one year move with the business cycle. A low price-to-earnings ratio on one year of earnings can be a company at the top of its cycle, which is one of the ways [a screen for undervalued stocks ends up with value traps](/articles/undervalued-stocks).

John Campbell and Robert Shiller applied that advice to the whole market. In [Stock Prices, Earnings, and Expected Dividends](https://doi.org/10.1111/j.1540-6261.1988.tb04598.x){:target="_blank"} (Journal of Finance, 1988) they showed that a long average of real earnings helps to forecast what shareholders receive, and in [Valuation Ratios and the Long-Run Stock Market Outlook](http://www.econ.yale.edu/~shiller/online/jpmalt.pdf){:target="_blank"} (Journal of Portfolio Management, 1998) they divided the price by the average of ten years of real earnings. That ratio explained 37% of the growth of share prices over the next ten years in their yearly data.

The ratio became known as the cyclically adjusted price-to-earnings ratio, or CAPE. I set it against the return per year over the ten years after each month, with dividends reinvested and after consumer prices. The fit is a straight line of that return on the logarithm of CAPE. The ratio itself, and in the other tabs the return that followed against the line and the fit over shorter and longer periods:

{% capture code_fit %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# CAPE, and the return per year after inflation over the years after each month, with dividends reinvested
cape = shiller["CAPE"].dropna()
log_cape = np.log(cape)
total_return = shiller["Real Total Return Price"]


def ahead(series, years):
    return (series.shift(-12 * years) / series) ** (1 / years) - 1


def fit(x, y):
    both = pd.concat([x, y], axis=1).dropna()
    slope, intercept = np.polyfit(both.iloc[:, 0], both.iloc[:, 1], 1)
    r_squared = np.corrcoef(both.iloc[:, 0], both.iloc[:, 1])[0, 1] ** 2
    return {"slope": slope, "intercept": intercept, "r_squared": r_squared, "months": len(both)}


# a straight line of the return of the next ten years on the logarithm of CAPE
next_ten_years = ahead(total_return, 10).reindex(cape.index)
line = fit(log_cape, next_ten_years)
on_the_line = (line["intercept"] + line["slope"] * log_cape).where(next_ten_years.notna())
per_doubling_of_cape = line["slope"] * np.log(2)

# the share of the variation in the return that CAPE explained, per horizon
explained = {years: fit(log_cape, ahead(total_return, years).reindex(cape.index))["r_squared"] for years in [1, 3, 5, 10, 15, 20]}
```
{% endcapture %}
{% include ft-chart.html id="cape-fit" src="/assets/data/article-charts.json" label="CAPE of the S&P Composite index from 1881 to 2025, the return per year after inflation of the ten years after each month against a fitted line, and the share of the variation in the return that CAPE explained over 1 to 20 years" code=code_fit mcp="Using Robert Shiller's US stock market data, what were the CAPE and the real total return price of the S&P Composite index in December 1920, December 1930, December 1999 and December 2009, and what return per year after inflation does that give for the ten years after December 1920 and after December 1999?" %}

**Between January 1881 and December 2015 CAPE explained 27% of the variation in the return of the next ten years.** Every doubling of the ratio went with a return that was 4.7 percentage points a year lower. On the line a CAPE of 10 gave 9.6% a year and a CAPE of 30 gave 2.2%.

The other 73% came from things the ratio doesn't capture. For example, in December 2015 CAPE was 26.0 and the line gave 3.2% a year, while the ten years that followed returned 11.2%. The second tab shows more decades like that one, both above and below the line.

The ratio did better over longer horizons. Over one year CAPE explained 4% of the variation in the return, which is close to nothing, over five years 15% and over 20 years 39%.

## The Cheapest Fifth Returned 10.8% a Year, the Dearest 3.5%

A share of the variation is hard to use in a return assumption, so the second view sorts the 1,620 starting months by their CAPE and cuts them into five groups of equal size. The average return of the next ten years in each group, and in the second tab the lowest and the highest:

{% capture code_fifths %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

# CAPE, and the return per year after inflation over the ten years after each month, with dividends reinvested
cape = shiller["CAPE"].dropna()
total_return = shiller["Real Total Return Price"]
next_ten_years = ((total_return.shift(-120) / total_return) ** (1 / 10) - 1).reindex(cape.index)

# five groups of starting months of equal size, from the lowest CAPE to the highest
months = pd.DataFrame({"CAPE": cape, "Next ten years": next_ten_years}).dropna()
months["Fifth"] = pd.qcut(months["CAPE"], 5, labels=False)
groups = months.groupby("Fifth")

fifths = pd.DataFrame({
    "CAPE from": groups["CAPE"].min(),
    "CAPE to": groups["CAPE"].max(),
    "Average": groups["Next ten years"].mean(),
    "Lowest": groups["Next ten years"].min(),
    "Highest": groups["Next ten years"].max(),
    "Start of the lowest": groups["Next ten years"].idxmin(),
    "Start of the highest": groups["Next ten years"].idxmax(),
    "Months": groups["Next ten years"].size(),
    "Months with a loss": groups["Next ten years"].apply(lambda returns: int((returns < 0).sum())),
})
```
{% endcapture %}
{% include ft-chart.html id="cape-fifths" src="/assets/data/article-charts.json" label="Average, lowest and highest return per year after inflation of the S&P Composite index over the next ten years for five groups of months sorted by CAPE, 1881 to 2015" code=code_fifths mcp="Using Robert Shiller's US stock market data, what was the CAPE of the S&P Composite index in December of every year from 1881 to 2015, and in which of those years was it below 11.1 or above 21.3?" %}

**The cheapest fifth of months, with a CAPE of up to 11.1, returned 10.8% a year over the next ten years, and the dearest fifth, above 21.3, returned 3.5%.** The three groups in between returned 7.2%, 6.4% and 5.6%, so the order holds from one end to the other.

The second tab shows how far the decades within each group were apart. Starting from the cheapest fifth, shares never lost money over ten years, and the lowest return was 1.2% a year, from November 1913. Starting from the dearest fifth, they lost in 92 of 324 months. However, the best decade in that dearest group, from June 2011, returned 12.8% a year, which is more than the average of the cheapest, so a high CAPE made a poor decade more likely without ruling out a good one.

## The Ratio Falling Back Took 5.1 Points a Year

The return of ten years has three parts: the dividends, the growth of the earnings in the ratio, and the change in the ratio itself. Campbell and Shiller's point in 1998 was that a high ratio has to be followed by either faster growth of earnings or slower growth of prices, and that the adjustment came through prices. They found that the ratio explained less than 4% of the growth of ten-year earnings. What a doubling of CAPE was followed by, per part, with both halves of the history in the other tabs:

{% capture code_parts %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

cape = shiller["CAPE"].dropna()
log_cape = np.log(cape)
real_price = shiller["Real Price"].reindex(cape.index)
total_return = shiller["Real Total Return Price"].reindex(cape.index)
ten_year_earnings = real_price / cape


def ahead(series, years=10):
    return (series.shift(-12 * years) / series) ** (1 / years) - 1


def fit(x, y):
    both = pd.concat([x, y], axis=1).dropna()
    slope, intercept = np.polyfit(both.iloc[:, 0], both.iloc[:, 1], 1)
    r_squared = np.corrcoef(both.iloc[:, 0], both.iloc[:, 1])[0, 1] ** 2
    return slope, r_squared


# the return of the next ten years and its three parts
parts = {
    "Dividends": (1 + ahead(total_return)) / (1 + ahead(real_price)) - 1,
    "Growth of ten-year earnings": ahead(ten_year_earnings),
    "Change in CAPE": ahead(cape),
    "Return": ahead(total_return),
}

# what went with a CAPE twice as high: the slope on the logarithm of CAPE times the logarithm of two
periods = {"1881 to 2015": ("1881-01", "2015-12"), "1881 to 1949": ("1881-01", "1949-12"), "1950 to 2015": ("1950-01", "2015-12")}
per_doubling, explained = {}, {}
for label, (start, end) in periods.items():
    fits = {name: fit(log_cape.loc[start:end], part.loc[start:end]) for name, part in parts.items()}
    per_doubling[label] = {name: slope * np.log(2) for name, (slope, r_squared) in fits.items()}
    explained[label] = {name: r_squared for name, (slope, r_squared) in fits.items()}
per_doubling, explained = pd.DataFrame(per_doubling), pd.DataFrame(explained)
```
{% endcapture %}
{% include ft-chart.html id="cape-parts" src="/assets/data/article-charts.json" label="Difference in the return per year of the next ten years that went with a doubling of CAPE, split into dividends, the growth of ten-year earnings and the change in CAPE, 1881 to 2015" code=code_parts mcp="Using Robert Shiller's US stock market data, what were the CAPE, the real price and the real total return price of the S&P Composite index in December 1949, December 1959, December 1999 and December 2009, and how much of the change in the real price over each of those ten years came from the change in CAPE?" %}

**A CAPE twice as high was followed by a ratio that fell 5.1 percentage points a year faster, and by a return that was 4.7 points lower.** Dividends took another 1.6 points, because a high price means a low dividend yield. The earnings in the ratio grew 2.1 points a year faster, which gave part of it back.

In this monthly data the earnings did respond, more than in Campbell and Shiller's yearly data to 1997. After a high CAPE the ten-year earnings grew faster, in both halves of the history, which is what you would expect in an efficient market. However, it wasn't enough to make up for the fall in the ratio, which was more than twice as large as the extra growth of earnings, 6.9 points against 2.1 before 1950 and 5.4 against 1.9 after it.

Most of what CAPE predicted was therefore the change in CAPE itself. This is also the weak spot of the measure, because the forecast depends on a level that the ratio returns to, and the next section shows that this level moved.

## From 1988 the Plain Average Forecast Better Than CAPE

The line in the first chart uses every decade from 1881 to 2015, which nobody had at the time. To see how much that matters, I split the history at 1988, the year of Campbell and Shiller's first article, and made the forecast again for every month with only the decades that had already ended. I compare it with the simplest forecast there is, the average return of those same decades. Both forecasts against what followed, with the average miss and CAPE against its own average in the other tabs:

{% capture code_check %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data().astype(float)
shiller.index = shiller.index.astype(str)

cape = shiller["CAPE"].dropna()
log_cape = np.log(cape)
total_return = shiller["Real Total Return Price"]
next_ten_years = ((total_return.shift(-120) / total_return) ** (1 / 10) - 1).reindex(cape.index)

# for every month: the line fitted on the starting months whose ten years had ended, and the average of those decades
known_cape, known_return = log_cape.to_numpy(), next_ten_years.to_numpy()
rows = []
for position in range(len(cape)):
    ended = position - 120
    if ended < 240 or np.isnan(known_return[position]):
        continue
    slope, intercept = np.polyfit(known_cape[: ended + 1], known_return[: ended + 1], 1)
    rows.append({
        "Month": cape.index[position],
        "Forecast from CAPE": intercept + slope * known_cape[position],
        "Forecast from the average": known_return[: ended + 1].mean(),
        "Next ten years": known_return[position],
    })
forecasts = pd.DataFrame(rows).set_index("Month")

# the average miss of both forecasts before and after 1988
check = {}
for label, period in {"1911 to 1987": forecasts.loc[:"1987-12"], "1988 to 2015": forecasts.loc["1988-01":], "1911 to 2015": forecasts}.items():
    miss_cape = period["Next ten years"] - period["Forecast from CAPE"]
    miss_average = period["Next ten years"] - period["Forecast from the average"]
    check[label] = {
        "Miss of CAPE": miss_cape.abs().mean(),
        "Miss of the average": miss_average.abs().mean(),
        "Return above the forecast from CAPE": miss_cape.mean(),
        "Out-of-sample R-squared": 1 - (miss_cape**2).sum() / (miss_average**2).sum(),
    }
check = pd.DataFrame(check).T

# CAPE against its own average over all months up to each month
running_average = cape.expanding().mean()
above_since_1990 = (cape > running_average).loc["1990-01":]
months_above, months_since_1990 = int(above_since_1990.sum()), len(above_since_1990)

# the decades that don't overlap: every tenth January from 1881 to 2011
separate = pd.DataFrame({"CAPE": log_cape, "Return": next_ten_years}).dropna()
separate = separate[[month[5:] == "01" and int(month[:4]) % 10 == 1 for month in separate.index]]
explained_in_separate_decades = np.corrcoef(separate["CAPE"], separate["Return"])[0, 1] ** 2

# January 1997 to January 2007: the price and the return after inflation
price_change = shiller["Real Price"]["2007-01"] / shiller["Real Price"]["1997-01"] - 1
return_with_dividends = total_return["2007-01"] / total_return["1997-01"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cape-check" src="/assets/data/article-charts.json" label="Return per year after inflation of the next ten years against a forecast from CAPE and a forecast from the average return, both made with only the decades that had ended, 1911 to 2015, with the average miss before and after 1988 and CAPE against its own average since 1881" code=code_check mcp="Using Robert Shiller's US stock market data, what were the CAPE, the real price and the real total return price of the S&P Composite index in January 1997 and in January 2007, and by how much did the real price and the real total return price change between those two months?" %}

**From 1988 to 2015 the forecast from CAPE missed the return of the next ten years by 5.4 percentage points a year on average, and the plain average of earlier decades by 4.2.** Before 1988 it was the other way around, 4.6 points for CAPE against 5.2 for the average. Nearly all of the later miss was in one direction, because the returns came out 5.4 points a year above the forecast.

Campbell and Shiller's own article is the best-known case. In January 1997 the ratio was 28, a record in their yearly data, and they wrote that it predicted a real value of the market 40% lower ten years on. In January 2007 the index stood 46.1% higher after inflation, and 70.5% with dividends. The ratio did come down later, to a low of 13.3 in March 2009, which was 12 years after the forecast and after the ten years it covered.

The average that the ratio is supposed to return to is a problem as well. CAPE averaged 14.6 from 1881 to 1989 and 27.1 from 1990 to 2025. From January 1990 it was above its own average since 1881 in 425 of 432 months, every month except November 2008 to May 2009. A rule that calls shares expensive above the long-run average would have done so for nearly all of those 36 years, and the data can't tell whether the level moved for good or the way back had yet to come in December 2025.

Other than that, there are far fewer observations than it seems. The 1,620 months overlap, and the history holds 14 decades that don't, starting every tenth January from 1881 to 2011. On those 14 the ratio explained 28% of the variation, about the same as on all months, but with so few points that is at the edge of what chance could give. The period from 1988 holds fewer than four separate decades. That the plain average did better there could simply be chance, so it is no proof that CAPE has stopped working.

## What This Means for a Valuation Signal

CAPE did separate the good decades from the poor ones. A low ratio was followed by 10.8% a year on average and no losing decade, a high one by 3.5% a year and a loss in 92 of 324 months. That is useful for a return assumption over ten years or more. For a view on the next year CAPE can be left out, since it explained only 4% of the variation in that return.

How high the return will be is harder to say. The line has to be estimated, and from 1988 the estimate made with the data of each month was further off than the average of earlier decades, with a miss of 5.4 points a year against 4.2. Someone who uses CAPE in a return assumption also assumes a level that the ratio returns to, and that level was 14.6 from 1881 to 1989 and 27.1 from 1990.

Most of the effect came from the ratio falling back, 5.1 points a year for every doubling, and about a third from a lower dividend yield, which doesn't depend on a return to any average. In December 2025, where this data ends, CAPE was 39.6 and the line over the whole history gave 0.4% a year for the ten years after. The same line gave 3.2% in December 2015, and the return was 11.2%. All of this is one country over 14 separate decades, without costs or taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the price, dividend and earnings of the S&P Composite index, the consumer price index, the real price, the real total return price and the cyclically adjusted price-to-earnings ratio (CAPE), which starts in January 1881.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month. CAPE divides the real price by the average of the real earnings per share of the past ten years. The real total return price reinvests one twelfth of the yearly dividend each month.

**What I did to it:** the return of the next ten years is the growth per year of the real total return price over the 120 months after each month, for the 1,620 starting months from January 1881 to December 2015. The fit is an ordinary least squares line of that return on the natural logarithm of CAPE, and the effect of a doubling is the slope times the logarithm of two. The fifths are five groups of months of equal size sorted by CAPE. The return is split into dividends (the return with dividends divided by the return on price alone), the growth of the ten-year average of real earnings (the real price divided by CAPE) and the change in CAPE. For the forecasts with the data of the time I fitted the line again for every month from January 1911 on the starting months whose ten years had ended, and compared it with the average return of those same decades. On the 14 decades that don't overlap, the slope of the line has a t-value of -2.2.

**Limits:** the months overlap, so the fit rests on about 14 independent decades. Monthly averages make falls smaller than daily closes would. Nobody could buy this index for most of the period, and no costs or taxes are taken off. Accounting rules for earnings changed over 145 years, and so did the share of profits paid out as dividends instead of share buybacks, and both affect what a given CAPE means. The result is for one country, the one whose market grew into the largest.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Campbell and Robert Shiller, [Valuation Ratios and the Long-Run Stock Market Outlook](http://www.econ.yale.edu/~shiller/online/jpmalt.pdf){:target="_blank"} (Journal of Portfolio Management, 1998), and their [update of 2001](https://ideas.repec.org/p/nbr/nberwo/8221.html){:target="_blank"} (NBER Working Paper 8221), which adds twelve countries. Ivo Welch and Amit Goyal, [A Comprehensive Look at the Empirical Performance of Equity Premium Prediction](https://doi.org/10.1093/rfs/hhm014){:target="_blank"} (Review of Financial Studies, 2008), on how predictors of the return on shares did with only the data of the time.

{% include ft-charts-script.html %}
