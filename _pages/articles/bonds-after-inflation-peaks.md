---
title: "Bonds After Inflation Peaks: The First Year Often Disappoints"
seo_title: "Bonds After Inflation Peaks: What 75 Years of Data Show"
date: 2034-06-20 15:00:00 +0200
last_modified_at: 2034-06-20
permalink: /articles/bonds-after-inflation-peaks
excerpt: "After the eight US inflation peaks since 1950, a 10-year Treasury earned about 4% a year after inflation over the next two years, twice the usual. In the first year yields often kept rising, and across 16 countries there was no such lead."
description: "Do bonds do well after inflation peaks? After eight US peaks since 1950, 10-year Treasuries earned about 4% a year above inflation over two years, twice the usual."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Once inflation has peaked, bond yields should come down and bond prices go up. I checked what a 10-year Treasury earned after every US inflation peak since 1950, and what bonds did after the peaks of 15 other countries."
key_points:
  - "After the eight US inflation peaks since 1950, a 10-year Treasury earned about 4% a year after inflation over the next two years, against about 2% for any two years. With eight peaks, that lead could simply be chance."
  - "The first year was often poor: the yield was higher a year after the peak in five of the eight cases, and the bond clearly beat inflation in only three."
  - "Across 16 countries from 1950 to 2020, bonds earned about the same in the two years after an inflation peak as in any two years. The peak itself is only known afterwards, and in the 1970s inflation fell by a third twice before going higher."
cover:
  image: /assets/images/articles/bonds-after-inflation-peaks/cover.jpg
  alt: "Woodblock print of Mount Fuji, its slopes coloured deep red with streaks of snow near the summit, under a blue sky full of rows of small white clouds."
  credit: "Fine Wind, Clear Morning (Red Fuji), Katsushika Hokusai, about 1830, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Red_Fuji_southern_wind_clear_morning.jpg"
  position: "50% 30%"
  creator: "Katsushika Hokusai"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In June 2022 US consumer prices were 9.1% higher than a year earlier, the fastest rise since November 1981. It was the peak: a year later inflation was down to about 3%. Yet a 10-year Treasury bought that month lost about 8% after inflation over the next two years, because the yield kept climbing, from about 3% to almost 5% in the autumn of 2023.

Do bonds do well once inflation has peaked? In the US, over two years, mostly yes. After the eight inflation peaks since 1950, a 10-year Treasury earned about 4% a year after inflation over the following two years, twice what any two years gave. But the first year was often poor, eight peaks are too few to rule out chance, and across 16 countries bonds did no better after a peak than at other times. I use Robert Shiller's monthly US consumer prices and 10-year Treasury yields from 1950 to December 2025, and the Jordà-Schularick-Taylor returns of 16 countries from 1950 to 2020.

## Yields Follow Inflation, Slowly

The idea goes back to Irving Fisher. In The Theory of Interest (1930) he argued that lenders ask for a higher money rate of interest when they expect prices to rise, to keep the real return they are after. Looking at British and American data, he also found that this happens late: "When prices begin to rise, money interest is scarcely affected", and the adjustment is "very slow".[^fisher] Yields catch up with inflation only after it has been around for a while.

That gives the prediction tested here. If yields still hold the inflation of the past when it peaks, they are too high for the lower inflation that follows. As inflation comes down, yields should fall and bond prices rise, so a bond bought at the peak should earn more than usual after inflation.

In the US the yield did follow inflation up and down, but with a delay, and never by the full amount:

{% capture code_path %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

inflation = shiller["Consumer Price Index"].pct_change(12)
rate = shiller["Long Interest Rate"]

# an inflation peak: at least 4% and the highest of the 24 months before and after it
peaks = []
for month in inflation.loc["1950-01":].index:
    if inflation[month] >= 0.04 and inflation[month] == inflation.loc[month - 24 : month + 24].max():
        if not peaks or (month - peaks[-1]).n > 24:
            peaks.append(month)

print(pd.DataFrame({"Inflation": inflation[peaks], "10-year yield": rate[peaks]}))
```
{% endcapture %}
{% include ft-chart.html id="bai-path" src="/assets/data/article-charts.json" label="US 12-month inflation and the 10-year Treasury yield, monthly, 1950 to 2025" code=code_path mcp="Using Robert Shiller's monthly data, show the 12-month change in the US consumer price index and the 10-year Treasury yield from January 1950 to December 2025. In which months did inflation reach a peak of at least 4 percent that was the highest of the 24 months before and after?" %}

I count a month as an inflation peak when inflation was at least 4% and higher than in any of the 24 months before and after it. That gives eight since 1950: the Korean War in 1951, the late 1960s, the two oil shocks of 1974 and 1980, the Gulf War in 1990, the energy prices of 2005 and 2008, and 2022, after the pandemic and Russia's invasion of Ukraine.

## Two Years After a Peak, Bonds Earned About Twice the Usual

To test it, I buy a 10-year Treasury in the month of the peak, roll it into a new one each month, and measure what it earned after inflation over the next two years. Here is that return for each peak, next to the average of all two-year periods since 1950:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

inflation = shiller["Consumer Price Index"].pct_change(12)

# a ten-year Treasury bought at par each month at Shiller's yield and sold a month later, after inflation
rate = shiller["Long Interest Rate"]
half = rate / 2
bond = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12
real = (1 + bond) / (1 + shiller["Consumer Price Index"].pct_change()) - 1

peaks = []
for month in inflation.loc["1950-01":].index:
    if inflation[month] >= 0.04 and inflation[month] == inflation.loc[month - 24 : month + 24].max():
        if not peaks or (month - peaks[-1]).n > 24:
            peaks.append(month)


def forward(month, months):
    returns = real.loc[month + 1 : month + months]
    return (1 + returns).prod() - 1 if len(returns) == months else None


after = pd.DataFrame({"First year": {m: forward(m, 12) for m in peaks}, "Two years, a year": {m: (1 + forward(m, 24)) ** 0.5 - 1 for m in peaks}})
any_month = pd.Series({m: forward(m, 24) for m in real.loc["1950-01":].index}).dropna()

print(after.round(3))
print("Average after a peak:", round(after["Two years, a year"].mean(), 3), "Any two years:", round((1 + any_month.mean()) ** 0.5 - 1, 3))
```
{% endcapture %}
{% include ft-chart.html id="bai-after" src="/assets/data/article-charts.json" label="Real return of a 10-year US Treasury over the two years and the first year after each of eight inflation peaks since 1950" code=code_after mcp="Using Robert Shiller's monthly 10-year Treasury yield and consumer price index, what did a 10-year Treasury bought at par and rolled every month return after inflation in the 12 and 24 months after each US inflation peak since 1950 (June 2022, July 2008, March 1980 and the others), against all 24-month periods from 1950, with data to 31 December 2025?" %}

**Over the two years after a peak, the bond earned about 4% a year after inflation, against about 2% for any two years since 1950.** It beat inflation after seven of the eight peaks. The exception was 2022, when the Federal Reserve raised rates faster than in four decades. The best results came after 1969 and 1990, when the yield at the peak was already above inflation, and after 2008, when investors fled into Treasuries in the financial crisis.

That is in line with Fisher's prediction, but I would not lean on it too hard. Eight peaks are few, and a gap this size turned up in about one in five random draws of eight starting months. The lead could simply be chance.

## The First Year Was Often Poor

The two-year average hides a rough start. In the first twelve months the bond clearly beat inflation after only three of the eight peaks, while about half of all twelve-month periods since 1950 did. The reason is that yields often kept rising after inflation had turned:

{% capture code_yield %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

inflation = shiller["Consumer Price Index"].pct_change(12)
rate = shiller["Long Interest Rate"]

for peak in ["1974-12", "1980-03", "1990-10", "2022-06"]:
    month = pd.Period(peak, "M")
    top = rate.loc[month : month + 36].idxmax()
    print(peak, "yield at the peak", rate[month], "a year later", rate[month + 12], "highest", rate[top], "in", top)
    print(pd.DataFrame({"Inflation": inflation, "10-year yield": rate}).loc[month - 12 : month + 36].round(4))
```
{% endcapture %}
{% include ft-chart.html id="bai-yield" src="/assets/data/article-charts.json" label="US inflation and the 10-year Treasury yield from a year before to three years after the inflation peaks of 1974, 1980, 1990 and 2022" code=code_yield mcp="Using Robert Shiller's monthly data, show US 12-month consumer price inflation and the 10-year Treasury yield from March 1979 to March 1983. In which month did inflation peak, and in which month was the yield highest?" %}

**A year after the peak, the yield was higher than at the peak in five of the eight cases.** In 1980 it took a year and a half to top out, in September 1981, while Paul Volcker's Federal Reserve kept interest rates high to break inflation (the [Volcker shock](/articles/volcker-shock-1979)). In 2022 it took 16 months. Only in 1990 and 2008 did the yield peak in the same month as inflation.

This is Fisher's slow adjustment working the other way. Inflation of 9% does not turn into 3% overnight, and a central bank that wants to be sure it gets there keeps rates high on the way down. A bond bought at the peak first pays for that. How much it loses depends on how low its yield was to begin with, as the [comparison of 2022 and 1980](/articles/bond-duration-losses-2022) shows: in 1980 the high coupon made up for most of the fall in price.

## Other Countries Show No Lead

If the slow adjustment of yields were a general rule, bonds should do well after inflation peaks elsewhere too. The Jordà-Schularick-Taylor database has the yearly returns of government bonds in 16 countries from 1950 to 2020. With the same idea applied to yearly inflation (a year of at least 4% that was higher than the two years before and after it), there are 106 peaks. Only the US stands out:

{% capture code_world %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2020-12-31")

nominal = economics.get_long_run_asset_returns(asset_class="bonds", real=False, accept_licence=True).astype(float)
real = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True).astype(float)
inflation = (1 + nominal) / (1 + real) - 1

rows = {}
for country in real.columns:
    prices, returns = inflation[country].loc["1948":"2020"], real[country].loc["1950":"2020"]
    peaks = [y for y in prices.loc["1950":"2018"].index if prices[y] >= 0.04 and prices[y] == prices.loc[y - 2 : y + 2].max()]
    # the return a year over the two calendar years after a year
    two_years = lambda y: np.sqrt((1 + returns.get(y + 1, np.nan)) * (1 + returns.get(y + 2, np.nan))) - 1
    rows[country] = {
        "Peaks": len(peaks),
        "After a peak": np.nanmean([two_years(y) for y in peaks]),
        "All years": np.nanmean([two_years(y) for y in returns.loc["1950":"2018"].index]),
    }

print(pd.DataFrame(rows).T.sort_values("After a peak", ascending=False).round(3))
```
{% endcapture %}
{% include ft-chart.html id="bai-world" src="/assets/data/article-charts.json" label="Real government bond returns over the two years after an inflation peak against all two-year periods in 16 countries, 1950 to 2020" code=code_world mcp="Using the Jorda-Schularick-Taylor long-run returns on government bonds, nominal and real, for all 16 countries from 1950 to 2020, take inflation from the two and find the years in which it was at least 4 percent and higher than in the two years before and after. What did bonds return a year after inflation over the two years after those peak years, against all two-year periods?" %}

**Pooled over all 16 countries, bonds earned about 2.6% a year after inflation in the two years after a peak, against 2.7% in any two years.** Bonds did better after a peak in nine countries and worse in seven. In Portugal and Spain they even lost money after inflation in the two years after a peak, on average.

In this yearly data the US has the largest lead of the 16, so its result is not a quirk of the monthly measure. But a pattern that is clear in one country and absent from the pooled data of 16 is a weak basis for expecting it again. The database ends in 2020, so the peaks of 2022 are not in it.

## A Peak Is Only Known Afterwards

### Inflation Fell a Third Twice in the 1970s Before Going Higher

The test so far buys the bond in the month of the peak, which is only clear with hindsight. At the time, inflation that has started to come down can go up again. A more honest test waits for proof: the first month in which inflation has fallen to two thirds of its high, with the bond bought a month later, when the figure is out. In the 1970s that proof came twice, and both times it was wrong:

{% capture code_signal %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
shiller = shiller.loc[:"2025-12"].astype(float)

inflation = shiller["Consumer Price Index"].pct_change(12)
rate = shiller["Long Interest Rate"]
half = rate / 2
bond = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12
real = (1 + bond) / (1 + shiller["Consumer Price Index"].pct_change()) - 1

# signal: inflation at two thirds of its high since the last signal (a high of at least 4%);
# a new high counts once inflation is two points above its low and at least 4% again
signals, high, armed, low = [], -1.0, True, None
for month in inflation.loc["1950-01":].index:
    value = inflation[month]
    if not armed:
        low = min(low, value)
        if value >= low + 0.02 and value >= 0.04:
            armed, high = True, value
        continue
    high = max(high, value)
    if high >= 0.04 and value <= high * 2 / 3:
        signals.append((month, high))
        armed, low = False, value

for month, high in signals:
    returns = real.loc[month + 2 : month + 25]  # bought a month after the signal, held two years
    later = inflation.loc[month + 1 : month + 60].max()
    print(month, "high", round(high, 3), "two years, a year", round((1 + returns).prod() ** (12 / len(returns)) - 1, 3), "inflation went above the high within five years:", later > high)
```
{% endcapture %}
{% include ft-chart.html id="bai-signal" src="/assets/data/article-charts.json" label="US 12-month inflation and the 10-year Treasury yield, 1965 to 1990, with the months in which inflation had fallen to two thirds of its high" code=code_signal mcp="Using Robert Shiller's monthly data, show US 12-month consumer price inflation and the 10-year Treasury yield from January 1965 to December 1990. In which months had inflation fallen to two thirds of its previous high, and how high did it go in the five years after each of them?" %}

**In the autumns of 1971 and 1975 inflation had fallen by a third, and within a few years it was higher than before.** A bond bought after the 1971 signal lost about 2% a year after inflation over the next two years. Over the whole period since 1950 the rule gave nine signals, and on average the bond did well after them, about 6% a year after inflation over two years. Waiting for proof cost nothing on average, because the yield was usually higher by then.

### One Episode Carries the Real-Time Lead

That average leans on 1981. When inflation had fallen a third in the spring of 1981, the 10-year yield was about 14%, and the bond earned about 17% a year after inflation over the next two years as Volcker's tightening worked. Without that signal, the average of the other eight is about 4% a year, the same as the hindsight result.

The definition of a peak matters less. With a threshold of 3% instead of 4% there are twelve peaks, and the two-year result hardly changes. With a narrower or a wider window than 24 months it comes out somewhat higher.

## What This Means for a Bond Allocation

The textbook claim holds up. Bond yields carry expected inflation, and when inflation comes down for good, yields follow and bonds gain. Over two years after a US inflation peak, a 10-year Treasury did earn more than usual after inflation. What the data does not support is the idea that the peak itself is a good moment to buy. The yield was often higher a year later, the gain came mostly in the second year, and in other countries the lead was gone.

For a duration decision, I would read the turn in inflation as the start of a process instead of a signal on its own. What seemed to matter more was where the yield stood against inflation. When the yield was well above inflation, as at the peaks of 1969 and 1990 or by the spring of 1981, the bond did well quickly. When it was far below, as in 1951 and 2022, the bond first had to wait for the yield to catch up. That is my reading of eight cases, and I have not tested it as a rule. The series to watch are the yield against the latest inflation, the central bank's policy rate, and whether inflation keeps falling for a year, not just for a few months.

[^fisher]: [Irving Fisher, The Theory of Interest, 1930, chapter XIX, The Relation of Interest to Money and Prices (Library of Economics and Liberty)](https://www.econlib.org/library/YPDBooks/Fisher/fshToI.html?chapter_num=23#book-reader){:target="_blank"}

### Data and method

**Source:** Robert Shiller's monthly US stock market data, of which I use the consumer price index and the 10-year Treasury yield, January 1950 to December 2025; and the yearly nominal and real total returns on long-term government bonds of 16 countries in the [Jordà-Schularick-Taylor Macrohistory Database](https://www.macrohistory.net/database/){:target="_blank"} (release 6), 1950 to 2020, used under its non-commercial licence (CC BY-NC-SA 4.0).

**How the series is built:** Shiller's yield is the monthly average of the 10-year Treasury yield and his price index the US consumer price index. The Jordà-Schularick-Taylor returns include coupons and are in local currency; their real returns are deflated by each country's consumer prices.

**What I did to it:** inflation is the 12-month change in the price index. An inflation peak is a month with inflation of at least 4% and higher than in any of the 24 months before and after it, one per 24 months. The bond is a 10-year Treasury bought at par at Shiller's yield, sold a month later at the new yield with a month of coupon, and replaced by a new one; returns are deflated by the monthly change in the price index and annualised over two years. The baseline is the average of every two-year (or twelve-month) period starting from January 1950. To judge chance, I drew eight starting months at random 5,000 times: about one in five draws averaged at least as much as the eight peaks. For the other countries, a peak is a year with inflation of at least 4% and higher than in the two years before and after it, inflation being taken from the nominal and real bond returns, and the return is that of the next two calendar years. The real-time rule is described in the note of its chart; its returns start a month after each signal, to leave time for publication.

**Limits:** eight US peaks and nine signals are few, and the threshold and window were set by me. Until the [accord of March 1951 between the Treasury and the Federal Reserve](/articles/fed-treasury-accord-1951), the central bank held Treasury yields down, so the 1951 peak was not a free market; without it the two-year average is 4.7% a year. The bond is a constant-maturity model without trading costs or taxes, and the yearly data for other countries can't place a peak within the year.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data and the Jordà-Schularick-Taylor returns ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Irving Fisher, [The Theory of Interest](https://www.econlib.org/library/YPDBooks/Fisher/fshToI.html){:target="_blank"} (1930), chapter XIX, on how slowly interest rates follow prices. Òscar Jordà, Katharina Knoll, Dmitry Kuvshinov, Moritz Schularick and Alan M. Taylor, [The Rate of Return on Everything, 1870-2015](https://doi.org/10.1093/qje/qjz012){:target="_blank"} (Quarterly Journal of Economics, 2019), on the data for the 16 countries. [Stocks during inflation](/articles/stocks-during-inflation), on what high inflation did to shares.

{% include ft-charts-script.html %}
