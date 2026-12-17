---
title: "How Well the CAPE Ratio Predicted Ten-Year Returns"
seo_title: "CAPE Ratio Predictive Power: Ten-Year Returns Since 1881"
date: 2027-01-07 15:00:00 +0100
last_modified_at: 2027-01-07
permalink: /articles/cape-ratio-predictive-power
excerpt: "Since 1881, US shares bought when the CAPE ratio was low returned about three times as much over the next ten years as shares bought when it was high. Turning the ratio into an exact forecast worked far less well."
description: "CAPE ratio predictive power, 1881 to 2025: a low CAPE was followed by about three times the ten-year return of a high one, but forecasts made at the time missed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "The cyclically adjusted price-to-earnings ratio is in most long-term return assumptions. Over 145 years it sorted good decades from poor ones, but a forecast made with only the data of the time was no better than the plain average."
key_points:
  - "US shares bought when CAPE was among the lowest fifth of its history returned about 11% a year after inflation over the next ten years. Bought when it was among the highest fifth, they returned about 3.5%."
  - "CAPE says a lot about the next ten years and next to nothing about the next year."
  - "Since 1988 a forecast from CAPE made with only the data of the time missed by more than the plain average of earlier decades, because the ratio stayed far above its old average."
cover:
  image: /assets/images/articles/cape-ratio-predictive-power/cover.jpg
  alt: "Black-and-white photo of an office in 1939 with two women writing at desks and a man reading at a machine, and stock and bond tickers under glass domes with paper tape running onto the desk."
  credit: "Archie Lockhead's office force with stock and bond tickers, Harris & Ewing, 23 February 1939, public domain (Library of Congress, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Archie_Lockhead%27s_office_force_with_stock_%26_bond_tickers,_2-23-39_LCCN2016875089.jpg"
  position: "50% 40%"
  creator: "Harris & Ewing"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In December 1999, at the height of the dotcom bubble, US shares cost 44 times their average earnings of the past ten years, the highest in data that starts in 1881. Over the next ten years they lost about 3% a year after inflation.

Does a high price like that predict a poor decade? The textbook says that whoever pays a high price for earnings gets a lower return later, and over the long run the data agrees. Shares bought when the ratio was low returned about three times as much over the next ten years as shares bought when it was high. That makes it one of the few inputs a pension fund or a strategic asset mix has for the return on shares over a decade.

Putting an exact number on that decade worked far less well. Since 1988, a forecast from the ratio made with only what was known at the time missed by more than the plain average return of earlier decades. So the price you pay still matters, and a rough direction is about all the ratio gives. This is a test of one ratio on one market, the US, with Robert Shiller's monthly US stock market data from 1871 to 2025.

## A High CAPE Was Followed by Lower Returns

The idea goes back to Security Analysis (1934), in which Benjamin Graham and David Dodd advised to value a share on its average earnings of "not less than five years, preferably seven or ten years", because the earnings of one year move with the business cycle. A low price-to-earnings ratio on one year of earnings can be a company at the top of its cycle, which is one of the ways [a screen for undervalued stocks ends up with value traps](/articles/undervalued-stocks).

John Campbell and Robert Shiller applied that advice to the whole market. In [Stock Prices, Earnings, and Expected Dividends](https://doi.org/10.1111/j.1540-6261.1988.tb04598.x){:target="_blank"} (Journal of Finance, 1988) they showed that a long average of real earnings helps to forecast what shareholders receive, and in [Valuation Ratios and the Long-Run Stock Market Outlook](http://www.econ.yale.edu/~shiller/online/jpmalt.pdf){:target="_blank"} (Journal of Portfolio Management, 1998) they divided the price by the average of ten years of earnings after inflation. That ratio became known as the cyclically adjusted price-to-earnings ratio, or CAPE, and it has swung widely since 1881:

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

I set CAPE in each month against the return of the ten years that followed, with dividends reinvested and after inflation. **A CAPE twice as high went with a return about 5 percentage points a year lower over the next ten years.** On that line a CAPE of 10 pointed to almost 10% a year and a CAPE of 30 to about 2%.

The line is a rough one. Of the differences between one decade's return and another's, CAPE accounted for about a quarter, and the rest came from things the ratio doesn't capture. In December 2015, for example, the line pointed to about 3% a year, and the ten years that followed returned 11%. Over a single year the ratio said next to nothing about the return, and the longer the horizon, the more it said.

## Cheap Starts Returned About Three Times as Much as Dear Ones

A line through a cloud of decades is hard to use in a return assumption. A simpler question is what an investor got who bought when shares were cheap, and what one got who bought when they were dear. So I sorted every month from 1881 to 2015 by its CAPE and cut them into five groups of equal size:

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

**Shares bought in the cheapest fifth of months returned about 11% a year after inflation over the next ten years, and those bought in the dearest fifth about 3.5%.** Each step from cheap to dear came with a lower return, so the order holds from one end to the other.

The decades within a group were far apart. Bought cheap, shares never lost money over the next ten years. Bought dear, they lost money in a bit more than a quarter of the cases. Even so, the best decade that started dear, from 2011, did better than the average cheap one. A high CAPE made a poor decade more likely without ruling out a good one.

## Most of It Came From the Ratio Falling Back

A high price for earnings can come down in two ways: the earnings catch up, or the price falls back. Campbell and Shiller found in 1998 that it was nearly always the price. The return of a decade is made of the dividends, the growth of earnings and the change in the ratio itself, so I looked at how each of them followed a high CAPE:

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

**Most of the lower return after a high CAPE came from the ratio itself falling back.** A high price also meant a low dividend yield, which took a smaller part. Earnings did grow faster after a high CAPE, in both halves of the history and more than Campbell and Shiller found, but that made up for less than half of the fall in the ratio.

This is also the weak spot of the measure. A forecast from CAPE assumes the ratio returns to some normal level, and the next section shows that this level moved.

## Since 1988 the Plain Average Forecast Better Than CAPE

The line in the first chart was drawn with every decade from 1881 to 2015, which nobody had at the time. So for every month I made the forecast again with only the decades that had already ended, and set it against the simplest forecast there is, the average return of those same decades. I split the history at 1988, the year of Campbell and Shiller's first article:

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

**Since 1988 the forecast from CAPE missed the return of the next ten years by more than the plain average did, about 5 percentage points a year against about 4.** Before 1988 it was the other way around. The later misses were nearly all in one direction, because returns kept coming out well above what CAPE pointed to.

Campbell and Shiller's own article is the best-known case. In January 1997 the ratio was at a record in their yearly data, and they wrote that it pointed to a market about 40% lower after inflation ten years on. Ten years later it stood almost half higher. The ratio did fall to its low of about 13 in the crash of 2009, but that was twelve years after the forecast and after the decade it covered.

The level the ratio is supposed to return to moved as well. CAPE averaged about 15 before 1990 and about 27 since. A rule that calls shares expensive above the long-run average would have done so in nearly every month since 1990, except during the worst of the 2008 crisis. The data can't tell whether that level moved for good or the way back is still to come.

There is also less evidence than the long history suggests. Ten-year periods that start a month apart share almost all of their years, so 145 years hold only 14 decades that don't overlap, and fewer than four of them since 1988. That the plain average did better there could simply be chance, so it is no proof that CAPE has stopped working.

## What This Means for a Valuation Signal

CAPE did separate the good decades from the poor ones. Shares bought cheap returned about three times as much over the next ten years as shares bought dear, and never lost money over a decade. That is useful for a return assumption over ten years or more. For a view on the next year CAPE can be left out.

How high the return will be is much harder to say. Since 1988 a forecast from CAPE made at the time was further off than the plain average of earlier decades, mostly because the ratio stayed far above its old average. Whoever uses CAPE in a return assumption also assumes the level it returns to, and that level is exactly what moved.

In December 2025, where this data ends, CAPE was about 40, close to its 1999 record, and the line over the whole history pointed to almost nothing a year after inflation for the next ten years. The same line pointed to about 3% in December 2015, and the return was 11%. All of this is one country with 14 separate decades, without costs or taxes.

### Data and method

**Source:** Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, January 1871 to December 2025: the price, dividend and earnings of the S&P Composite index, the consumer price index, the real price, the real total return price and the cyclically adjusted price-to-earnings ratio (CAPE), which starts in January 1881.

**How the series is built:** the index is the S&P 500 from 1957, the S&P 90 from 1926 and before that the index of New York shares built by the Cowles Commission. Prices are the average of the daily closes in each month. CAPE divides the real price by the average of the real earnings per share of the past ten years. The real total return price reinvests one twelfth of the yearly dividend each month.

**What I did to it:** the return of the next ten years is the growth per year of the real total return price over the 120 months after each month, for the 1,620 starting months from January 1881 to December 2015. The fit is an ordinary least squares line of that return on the natural logarithm of CAPE, and the effect of a doubling is the slope times the logarithm of two. The fifths are five groups of months of equal size sorted by CAPE. The return is split into dividends (the return with dividends divided by the return on price alone), the growth of the ten-year average of real earnings (the real price divided by CAPE) and the change in CAPE. For the forecasts with the data of the time I fitted the line again for every month from January 1911 on the starting months whose ten years had ended, and compared it with the average return of those same decades. On the 14 decades that don't overlap, the slope of the line has a t-value of -2.2.

**Limits:** the months overlap, so the fit rests on about 14 independent decades. Monthly averages make falls smaller than daily closes would. Nobody could buy this index for most of the period, and no costs or taxes are taken off. Accounting rules for earnings changed over 145 years, and so did the share of profits paid out as dividends instead of share buybacks, and both affect what a given CAPE means. The result is for one country, the one whose market grew into the largest.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Campbell and Robert Shiller, [Valuation Ratios and the Long-Run Stock Market Outlook](http://www.econ.yale.edu/~shiller/online/jpmalt.pdf){:target="_blank"} (Journal of Portfolio Management, 1998), and their [update of 2001](https://ideas.repec.org/p/nbr/nberwo/8221.html){:target="_blank"} (NBER Working Paper 8221), which adds twelve countries. Ivo Welch and Amit Goyal, [A Comprehensive Look at the Empirical Performance of Equity Premium Prediction](https://doi.org/10.1093/rfs/hhm014){:target="_blank"} (Review of Financial Studies, 2008), on how predictors of the return on shares did with only the data of the time.

{% include ft-charts-script.html %}
