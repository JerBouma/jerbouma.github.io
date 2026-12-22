---
title: "Do Rising Oil Prices Hurt Stocks?"
seo_title: "Oil Prices and the Stock Market: When They Moved Together"
date: 2033-09-27 15:00:00 +0200
last_modified_at: 2033-09-27
permalink: /articles/oil-prices-and-stock-returns
excerpt: "US shares lost 16% after inflation while the Gulf War doubled the price of oil in 1990, but rose 53% while oil nearly quadrupled after the pandemic. Why oil rose decided what shares did."
description: "Do rising oil prices hurt stocks? Oil shocks and the S&P 500 from 1960 to 2025: shares fell when an embargo or war cut supply, and moved with oil from 2008 to 2020."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Dearer oil is said to act like a tax on companies and consumers, so share prices should fall when it rises. Sixty-five years of oil prices show when that held."
key_points:
  - "In two of the three cuts in oil supply, the embargo of 1973 and the Gulf War of 1990, the S&P 500 with dividends lost 11% and 16% after inflation within months. In the three rebounds after a collapse in the oil price, shares rose."
  - "Month by month, oil and US shares had no steady link from 1974 to 2007 and moved together from 2008 to 2020, with a correlation of 0.49. From 2021 to 2025 the link was gone again."
  - "The link from 2008 to 2020 holds even without the crisis months of 2008 and 2020, but the split at 2008 was chosen after looking at the data, and the cause of an oil move is a reading, not something the prices show."
cover:
  image: /assets/images/articles/oil-prices-and-stock-returns/cover.jpg
  alt: "A field crowded with wooden oil derricks and storage tanks on flat land under a pale sky."
  credit: "Oil derricks at Spindletop, Texas, unknown photographer, printed in The Book of Texas, 1916, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Book_of_Texas_(1916)_(14586905859).jpg"
  position: "50% 60%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Iraq invaded Kuwait in August 1990, and by October the average price of a barrel of oil was twice what it had been in July. Over the same three months the S&P 500 with dividends lost 16% of its value after inflation, and the US economy was already in a recession.

Do rising oil prices hurt stocks? Mostly when the rise came from a cut in supply. In two of the three supply cuts, the Arab oil embargo of 1973 and the Gulf War of 1990, US shares fell. In the three times oil doubled as it recovered from a collapse, shares rose with it. Month by month, oil and shares had no steady link from 1974 to 2007, moved together from 2008 to 2020 and parted again after that. That matters for anyone who builds an oil shock into a stress test, because the sign of the equity loss depends on why oil moved. I use the World Bank's monthly oil price from 1960 and Robert Shiller's S&P 500 with dividends, after inflation, both to December 2025.

## Oil Shocks Came Before Most Recessions

The idea goes back to James Hamilton, who linked the US recessions after the Second World War to rises in the price of oil in 1983.[^ham] Looking back in 2011, he counted that all but one of the 11 recessions since the war came with a rise in the price of oil, the exception being the recession of 1960.[^ham2] The reasoning is that dearer oil takes money from consumers and raises the costs of companies, so spending and profits fall. Charles Jones and Gautam Kaul tested it on share prices in 1996 and found that the reaction of US and Canadian shares to oil shocks was fully explained by what the shocks later did to companies' real cash flows.[^jk] If the idea holds, shares should fall when oil rises.

The price of oil has moved in a few large jumps and falls since 1960. In prices of December 2025, a barrel cost about $10 in 1970 and about $90 in early 1974, after the Arab oil embargo:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1958-01-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)

# the World Bank's monthly oil price in US dollars of December 2025, deflated with Shiller's consumer price index
cpi = shiller["Consumer Price Index"]
real_oil = oil.loc["1960-01":"2025-12"] * cpi.loc["2025-12"] / cpi.loc[oil.loc["1960-01":"2025-12"].index]
print(real_oil.loc[["1970-01", "1974-01", "1980-04", "1986-07", "2008-06", "2020-04", "2025-12"]].round(1))
```
{% endcapture %}
{% include ft-chart.html id="osr-price" src="/assets/data/article-charts.json" label="The price of oil after inflation, 1960 to 2025" code=code_price mcp="Using the World Bank monthly crude oil price (the average of Brent, Dubai and WTI) from 1960 to December 2025, deflated with US consumer prices, what did a barrel cost in US dollars of December 2025 in each month?" %}

Until 1973 the large oil companies set the price, and it hardly moved for years at a time. After that, first OPEC and later the futures markets set it, and it at least doubled within a year six times. In 1973 and 1990 the cause was a cut in supply by an embargo or a war. In 1979 it was the Iranian revolution, which took most of Iran's output off the market. The other rises came after a collapse in the price.

## Shares Fell When an Embargo or a War Cut Supply

Every one of those large moves can be measured the same way. I took each time the oil price at least doubled or halved within 12 months and measured the S&P 500 with dividends after inflation over the months up to each peak or low. The rule finds ten such moves since 1960, and what shares did depended on what was behind each one:

{% capture code_episodes %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1958-01-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float).loc["1960-01":"2025-12"]
shares = economics.get_shiller_stock_market_data()["Real Total Return Price"].astype(float)


def episodes(kind):
    # every doubling (up) or halving (down) of the oil price within 12 months, from the turn to the peak or low
    low, high = oil.rolling(13, min_periods=1).min(), oil.rolling(13, min_periods=1).max()
    hit = oil / low >= 2 if kind == "up" else oil / high <= 0.5
    clusters, current = [], []
    for month, flag in hit.items():
        if flag:
            current.append(month)
        elif current:
            clusters.append(current)
            current = []
    if current:
        clusters.append(current)
    found = []
    for cluster in clusters:
        window = oil.loc[cluster[0] : cluster[-1]]
        end = window.idxmax() if kind == "up" else window.idxmin()
        before = oil.loc[end - 12 : end]
        start = before.idxmin() if kind == "up" else before.idxmax()
        if found and start <= found[-1][1]:
            better = oil[end] > oil[found[-1][1]] if kind == "up" else oil[end] < oil[found[-1][1]]
            found[-1] = (found[-1][0], end if better else found[-1][1])
        else:
            found.append((start, end))
    return pd.DataFrame([{"start": a, "end": b, "Oil": oil[b] / oil[a] - 1, "S&P 500 after inflation": shares[b] / shares[a] - 1} for a, b in found])


print(episodes("up").round(3))
print(episodes("down").round(3))
```
{% endcapture %}
{% include ft-chart.html id="osr-episodes" src="/assets/data/article-charts.json" label="US shares in every doubling and halving of the oil price within a year since 1960" code=code_episodes mcp="Using the World Bank monthly crude oil price and Shiller's S&P 500 real total return price from 1960 to December 2025, how much did US shares return after inflation in each period in which the oil price doubled or halved within 12 months?" %}

**When an embargo and a war cut the supply of oil, US shares fell: by 11% after inflation in the first months of the 1973 embargo, while oil rose almost fivefold, and by 16% in the three months after Iraq invaded Kuwait.** Over the whole year in which oil rose sixfold, shares lost 23%, but more than half of that came earlier in 1973, before the embargo. After the Iranian revolution of 1979, the third cut in supply, oil tripled and shares only just kept up with inflation. In the three rebounds, after the collapses of 1986, 1998 and 2020, shares rose every time, by more than half in the recovery from the pandemic.

The falls in the oil price split the same way. In 1986, when Saudi Arabia raised its output to win back market share, oil lost two thirds of its price and shares gained 24%. From 2014 to 2016, when US shale output grew and OPEC decided not to cut, oil fell even further and shares ended about level. In 2008 and 2020 oil collapsed because the world economy did. Shares lost a quarter in the five months after oil peaked in 2008, and in the pandemic they ended a little lower than a year before. [How the 2014 oil price crash unfolded](/articles/oil-price-crash-2014) and [the oil shock of 1990](/articles/oil-price-shock-1990) tell those stories in full.

Lutz Kilian and Cheolbeom Park made the same distinction in 2009, with a model of the oil market: the reaction of US shares to an oil price shock "differs greatly depending on whether the change in the price of oil is driven by demand or supply shocks".[^kp] My grouping of the ten moves by cause is a simpler reading of events, and the prices show what happened, not why.

## Month by Month, Oil and Shares Moved Together Only From 2008 to 2020

Ten moves are few. A broader test uses every month since 1974. The correlation measures how closely two series move together, from 0 for no link to 1 when they always move in the same direction. Over rolling five-year windows it stayed close to zero or below it for three decades, then jumped after the financial crisis:

{% capture code_corr %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1958-01-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float)
shares = economics.get_shiller_stock_market_data()["Real Total Return Price"].astype(float)

monthly = pd.DataFrame({"Oil": oil.pct_change(), "Shares": shares.pct_change()}).loc["1960-02":"2025-12"].dropna()

# the correlation of the monthly changes over rolling five-year windows
rolling = monthly["Oil"].rolling(60).corr(monthly["Shares"]).loc["1978-12":]
print(rolling[rolling.index.month == 12].round(2))

# the average monthly return of shares in each fifth of months, sorted by the change in the oil price
for start, end in [("1974-01", "2007-12"), ("2008-01", "2020-12"), ("2021-01", "2025-12")]:
    part = monthly.loc[start:end].copy()
    part["Fifth"] = pd.qcut(part["Oil"], 5, labels=False) + 1
    print(start, end, part["Oil"].corr(part["Shares"]).round(2), part.groupby("Fifth")["Shares"].mean().round(4).tolist())
```
{% endcapture %}
{% include ft-chart.html id="osr-corr" src="/assets/data/article-charts.json" label="Rolling five-year correlation of monthly changes in oil and US shares, and shares by fifth of oil months" code=code_corr mcp="Using the World Bank monthly crude oil price and Shiller's S&P 500 real total return price, what was the correlation of their monthly changes over rolling five-year windows from 1974 to December 2025, and what was the average monthly return of shares in each fifth of months sorted by the change in the oil price for 1974 to 2007, 2008 to 2020 and 2021 to 2025?" %}

**From 2008 to 2020 the correlation was 0.49, and in the fifth of months in which oil fell most, US shares lost 2.0% on average.** From 1974 to 2007 the correlation was close to zero over the whole period, and those same months were the best for shares, with a gain of 1.5% on average. Both gaps are too large to be chance. From 2021 to 2025 the link was gone again. Over those five years the correlation was a little below zero, with 2022 as the clearest case: after Russia invaded Ukraine that February, oil rose by about two fifths into June while shares lost almost a fifth.

Ben Bernanke gave a reason for the two to move together in 2016: when the world economy weakens, profits and the demand for oil fall together, so oil and shares both drop on the same news.[^bb] My reading is that from 2008 to 2020, with the financial crisis, the slow recovery and the pandemic, the news was mostly about demand, and that before and after it shocks to supply played a larger part.

## Where It Misleads: A Few Months Carry Part of the Result

The first check is whether a handful of crisis months make the link. Without the financial crisis from September 2008 to March 2009 and the pandemic months of early 2020, the correlation from 2008 to 2020 falls from 0.49 to 0.38. The link builds up more slowly after 2008, but it stays:

{% capture code_check %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1958-01-01", end_date="2025-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"].astype(float)
shares = economics.get_shiller_stock_market_data()["Real Total Return Price"].astype(float)

monthly = pd.DataFrame({"Oil": oil.pct_change(), "Shares": shares.pct_change()}).loc["1960-02":"2025-12"].dropna()

# leave out the Gulf War, the financial crisis and the first months of the pandemic
crisis = [month for start, end in [("1990-08", "1991-02"), ("2008-09", "2009-03"), ("2020-02", "2020-06")] for month in pd.period_range(start, end, freq="M")]
calm = monthly.drop(crisis, errors="ignore")

for start, end in [("1974-01", "2007-12"), ("2008-01", "2020-12"), ("2021-01", "2025-12"), ("1988-01", "1995-12")]:
    print(start, end, round(monthly.loc[start:end].corr().iloc[0, 1], 2), round(calm.loc[start:end].corr().iloc[0, 1], 2))
```
{% endcapture %}
{% include ft-chart.html id="osr-check" src="/assets/data/article-charts.json" label="Correlation of monthly changes in oil and US shares, with and without the crisis months" code=code_check mcp="Using the World Bank monthly crude oil price and Shiller's S&P 500 real total return price, what was the correlation of their monthly changes from 1974 to 2007, 2008 to 2020 and 2021 to 2025, with all months and without August 1990 to February 1991, September 2008 to March 2009 and February to June 2020?" %}

**The negative link of the early 1990s was mostly the Gulf War: without its seven months, the correlation from 1988 to 1995 goes from -0.51 to -0.17.** One war can set the sign of a five-year correlation, which is why that correlation swings so far over time.

The split at 2008 is one I chose after looking at the data, so it makes the change look sharper than it was. The correlation already rose in the mid-1980s for a while, and before the financial crisis there were years in which it fell well below zero.

Next to that, both series are monthly averages, which smooth out the sharpest days. A month in which oil spiked and fell back, such as the attack on Saudi Arabia's Abqaiq plant in September 2019, hardly shows up.

## What This Means for an Oil Stress Test

The textbook idea holds where it was first measured: in 1973 and 1990, when an embargo and a war cut the supply of oil, US shares fell, as Hamilton's recessions and Jones and Kaul's tests would predict. After the Iranian revolution of 1979 they held level. A rise in the oil price is not always a shock, though. When oil rose because the world economy recovered, shares rose with it, and when it fell because demand collapsed, shares fell too.

For a stress test, that means the scenario has to say why oil moves before it can say which way shares go. A supply shock pairs dearer oil with falling shares, as in 1973, 1990 and 2022. A demand shock moves both down together, as in 2008 and 2020. A correlation estimated on 2008 to 2020 would have put the wrong sign on the oil shock of 2022. For the same reason, oil was a different diversifier in each period: in the supply shocks it rose when shares fell, which is when a diversifier is worth most, and from 2008 to 2020 it fell with them. [Gold's record in the US bear markets](/articles/gold-stock-market-crashes) shows the same thing for another commodity: it helped in most crashes, but not in every one.

[^ham]: [James D. Hamilton, Oil and the Macroeconomy since World War II, Journal of Political Economy, 1983](https://doi.org/10.1086/261140){:target="_blank"}
[^ham2]: [James D. Hamilton, Historical Oil Shocks, NBER Working Paper 16790, 2011](https://www.nber.org/papers/w16790){:target="_blank"}
[^jk]: [Charles M. Jones and Gautam Kaul, Oil and the Stock Markets, Journal of Finance, 1996](https://doi.org/10.1111/j.1540-6261.1996.tb02691.x){:target="_blank"}
[^kp]: [Lutz Kilian and Cheolbeom Park, The Impact of Oil Price Shocks on the U.S. Stock Market, International Economic Review, 2009](https://doi.org/10.1111/j.1468-2354.2009.00568.x){:target="_blank"}
[^bb]: [Ben S. Bernanke, The relationship between stocks and oil prices, Brookings Institution, 19 February 2016](https://www.brookings.edu/articles/the-relationship-between-stocks-and-oil-prices/){:target="_blank"}

### Data and method

**Source:** the World Bank's Commodity Price Data (The Pink Sheet), crude oil average, monthly from January 1960, and Robert Shiller's US stock market data for the S&P 500, its dividends and the US consumer price index, both to December 2025.

**How the series is built:** the oil price is the average of Brent, Dubai and West Texas Intermediate, in US dollars per barrel, as the average of each month. Shiller's S&P 500 is also a monthly average of daily closes. Shares are measured throughout with dividends reinvested and after US inflation (Shiller's real total return price).

**What I did to it:** for the episodes, I took every time the oil price at least doubled or halved within 12 months, from the lowest (highest) month in the 12 months before the peak (low) to that peak (low), and merged moves that overlap; the rule found six rises and four falls. For the monthly tests I start in 1974, because the price hardly moved before then (in 116 months of the 1960s it did not change at all). I sorted the months of each period by the change in the oil price into five groups and averaged the return of shares in each. The worst fifth of oil months against the other months gives a t-value of 2.4 from 1974 to 2007, -3.2 from 2008 to 2020 and -0.1 from 2021 to 2025. With the S&P 500's price alone, without dividends and inflation, the correlation from 2008 to 2020 is 0.53 instead of 0.49.

**Limits:** ten large moves are few, and their names and causes are my reading of events. The split at 2008 was chosen after looking at the data. Monthly averages hide oil spikes that last days, and the S&P 500 holds oil companies, whose shares rise with oil by design.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the World Bank's commodity prices and Shiller's data ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Lutz Kilian, [Not All Oil Price Shocks Are Alike](https://doi.org/10.1257/aer.99.3.1053){:target="_blank"} (American Economic Review, 2009), which splits moves in the oil price into supply shocks, shifts in world demand and demand for oil itself, and shows why the link between oil and the economy keeps changing. [The oil crisis of 1973](/articles/oil-crisis-1973), on the embargo and what it did to markets and the economy. [Does diversification work in a crash?](/articles/diversification-in-a-crash), on how share markets move together when they fall.

{% include ft-charts-script.html %}
