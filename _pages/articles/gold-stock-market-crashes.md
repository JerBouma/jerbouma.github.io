---
title: "What Gold Did in Every Stock Market Crash Since 1971"
seo_title: "Gold During a Stock Market Crash: Every Bear Market Since 1971"
date: 2033-08-16 15:00:00 +0200
last_modified_at: 2033-08-16
permalink: /articles/gold-stock-market-crashes
excerpt: "Gold rose in four of the seven US bear markets since 1971 and fell in two. In the worst months for shares it did about what it did in any other month."
description: "What does gold do in a stock market crash? It rose in four of seven US bear markets from 1971 to 2025, fell in 1980-82 and 2022, and was sold in the panic weeks."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Gold is often called the place to hide when share prices fall. Half a century of US bear markets shows what it really did when shares fell, and why it was useful in a portfolio all the same."
key_points:
  - "Gold rose in four of the seven falls of 20% or more in the S&P 500 since 1971, was flat in 2020 and lost value in 1980-82 and 2022."
  - "In the worst tenth of months for US shares, gold rose 1.3% on average, against 0.8% in all months: a gap that could simply be chance."
  - "A tenth in gold lowered the worst fall of a US share portfolio from 49% to 44% between 1971 and 2025, at about the same return, but in the panic weeks of 2008 and 2020 gold was sold as well."
cover:
  image: /assets/images/articles/gold-stock-market-crashes/cover.jpg
  alt: "Two large gold bars lying crossed on a white background, each stamped with a serial number."
  credit: "Gold ingots, Szaaman, retouched by Amada44, public domain (via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Gold_Ingots_on_white_background.jpg"
  position: "50% 50%"
  creator: "Szaaman"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between October 2007 and March 2009, while the global financial crisis unfolded, the S&P 500 lost 57% of its value. Over the same months the price of gold rose by about a fifth.

Does gold hold up when share prices crash? Most of the time it did. In the seven falls of 20% or more in the S&P 500 since 1971 gold rose in four, was flat in one and lost value in two, in 1980-82 and in 2022. Month by month, gold moved on its own: in the worst months for shares it did about what it did in any other month, and in the panic weeks of 2008 and 2020 it was sold along with everything else. That makes gold a diversifier that lowered the risk of a share portfolio, which is what the textbooks say, but not insurance that pays out in every crash. I use the World Bank's monthly gold price, Robert Shiller's S&P 500 data and daily closes from August 1971, when [the dollar's link to gold ended](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"}, to December 2025.

## Gold Rose in Four of the Seven Bear Markets

Dirk Baur and Brian Lucey gave the idea its standard form in 2010.[^bl] They call an asset a hedge when it is uncorrelated with shares on average, and a safe haven when it is uncorrelated with shares, or moves against them, in a crash. A safe haven doesn't have to rise when shares fall, it only has to not fall with them. Studying US, British and German markets, they found that gold was both, but that the safe-haven effect was short-lived.

A bear market here is a fall of the S&P 500 of at least 20% from a record close, measured to the lowest close before the next record. There were seven since 1971, and gold went its own way in most of them:

{% capture code_bears %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1970-01-01", end_date="2025-12-31", benchmark_ticker=None)

spx = toolkit.get_historical_data()["Close"].dropna()
spx.index = pd.to_datetime(spx.index.astype(str))
gold.index, shiller.index = gold.index.to_timestamp(), shiller.index.to_timestamp()

# a 10-year Treasury bought at par and rolled every month at Shiller's long interest rate
rate = shiller["Long Interest Rate"]
before, discount = rate.shift(1), (1 + rate / 12) ** -119
bond = (1 + ((before / rate) * (1 - discount) + discount + before / 12 - 1).fillna(0)).cumprod()


def bear_markets(threshold):
    # falls of at least `threshold` from a record close, to the lowest close before the next record
    record, episodes, falling = spx.cummax(), [], False
    after = spx.loc["1971-08-15":]
    peak, low_value, low_day = record.loc[: after.index[0]].idxmax(), after.iloc[0], after.index[0]
    for day, value in after.items():
        if value == record[day]:
            if falling:
                episodes.append((peak, low_day))
            falling, peak, low_value, low_day = False, day, value, day
        else:
            if value < low_value:
                low_value, low_day = value, day
            falling = falling or value / record[day] - 1 <= -threshold
    if falling:
        episodes.append((peak, low_day))
    return episodes


def table(threshold):
    rows = {}
    for peak, low in bear_markets(threshold):
        first, last = peak.to_period("M").to_timestamp(), low.to_period("M").to_timestamp()
        rows[f"{peak.date()} to {low.date()}"] = {
            "S&P 500": spx[low] / spx[peak] - 1,
            "Gold": gold[last] / gold[first] - 1,
            "10-year Treasury": bond[last] / bond[first] - 1,
        }
    return pd.DataFrame(rows).T


print(table(0.20).round(3))
print(table(0.15).round(3))
```
{% endcapture %}
{% include ft-chart.html id="gcr-bears" src="/assets/data/article-charts.json" label="Change in the S&P 500, gold and 10-year Treasuries in each US bear market since 1971" code=code_bears mcp="Using the World Bank gold price and daily S&P 500 closes from August 1971 to 31 December 2025, how much did gold rise or fall in each fall of 20 percent or more in the S&P 500 from a record close, measured from the month of the record to the month of the low?" %}

**Gold rose in the 1973-74 crash, in 1987, in 2000-02 and in 2007-09, and lost value in 1980-82 and 2022.** In 2020, when the pandemic closed much of the economy and the S&P 500 lost a third in five weeks, gold ended about where it started.

The two losses have something in common. Both came while the Federal Reserve was raising interest rates hard against inflation: under Paul Volcker in the early 1980s, and in 2022, when US inflation reached its highest level in 40 years. The first also came straight after [gold's own peak of January 1980](/articles/gold-peak-1980), so gold was falling from a bubble of its own. My reading is that rising rates hurt gold, which pays no interest, but the Fed was raising rates in 1973-74 too, when gold more than doubled, and seven cases can't settle it.

Government bonds, the usual hedge for shares, did better in most of these falls. A 10-year Treasury gained in six of the seven, although in 1973-74, with prices rising fast, that small gain was a loss of about 15% after inflation. The exception was 2022, when bonds lost 16%, about twice what gold lost. Rising rates hit shares, bonds and gold together that year, and gold only fell less.

## In the Worst Months, Gold Did What It Usually Did

Seven bear markets are few, and each has its own story. A broader test is to take every month since 1971, sort the months into ten groups by how US shares did, and look at gold in each group. If gold were a reliable safe haven, it would do clearly better in the worst months for shares than in the good ones:

{% capture code_months %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)

# the S&P 500 with dividends reinvested, in dollars
total_return = shiller["Real Total Return Price"] * shiller["Consumer Price Index"]
monthly = pd.DataFrame({"Shares": total_return.pct_change(), "Gold": gold.pct_change()}).loc["1971-09":"2025-12"].dropna()

# ten groups of months, from the worst tenth for shares to the best
monthly["Tenth"] = pd.qcut(monthly["Shares"], 10, labels=False) + 1
print(monthly.groupby("Tenth")["Gold"].mean().round(4), monthly["Gold"].mean(), monthly[["Shares", "Gold"]].corr())

# the same test before and after 2000
for start, end in [("1971-09", "1999-12"), ("2000-01", "2025-12")]:
    part = monthly.loc[start:end]
    worst = part[part["Shares"] <= part["Shares"].quantile(0.1)]
    print(start, end, worst["Gold"].mean().round(4), part["Gold"].mean().round(4))
```
{% endcapture %}
{% include ft-chart.html id="gcr-months" src="/assets/data/article-charts.json" label="Average monthly change of the gold price by tenth of months for the S&P 500, September 1971 to December 2025" code=code_months mcp="Using the World Bank gold price and Shiller's S&P 500 total return from September 1971 to December 2025, what was the average monthly change of the gold price in the worst tenth of months for the S&P 500, and in all months?" %}

**In the worst tenth of months for US shares, gold rose 1.3% on average, against 0.8% in the average month.** That gap could simply be chance. Gold's best and worst months are spread over good and bad months for shares alike, and the correlation between the two, a measure of how closely they move together from 0 for not at all to 1 for in step, is about zero.

That is what Baur and Lucey meant by a hedge: on average, gold doesn't move with shares. It is also why gold lowers the risk of a share portfolio. What the months don't show is the stronger idea, that gold reliably rises when shares fall.

The pattern also changed over time. Before 2000 gold was flat in the worst months for shares, below its usual month. Since 2000 it rose about 1.8% in those months, about twice its usual month. The later period holds gold's long rise from 2001 and two crashes in which it did well, and 26 years of months are not enough to call that a lasting change.

## In the Panic Weeks Gold Was Sold Too

A month is long enough to hide what happens in the worst days of a crash. Daily gold prices from 2006 show the three most recent bear markets up close, and in the sharpest weeks of each, gold fell as well:

{% capture code_daily %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "GCUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-08-01", end_date="2025-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]

# each bear market since 2006, from the S&P 500's record close = 100 to its lowest close
for peak, low in [("2007-10-09", "2009-03-09"), ("2020-02-19", "2020-03-23"), ("2022-01-03", "2022-10-12")]:
    window = close.loc[peak:low].ffill()
    print((window / window.iloc[0] * 100).round(1).iloc[[0, -1]])
    print("gold's own largest fall:", round((window["GCUSD"] / window["GCUSD"].cummax() - 1).min(), 3))

# from the failure of Lehman Brothers to the low of November 2008, and gold from its high after the failure
print((close.loc["2008-11-20"] / close.loc["2008-09-12"] - 1).round(3))
print((close.loc["2008-11-13"] / close.loc["2008-09-22"] - 1).round(3))
```
{% endcapture %}
{% include ft-chart.html id="gcr-daily" src="/assets/data/article-charts.json" label="Gold and the S&P 500 day by day in the bear markets of 2007-09, 2020 and 2022" code=code_daily mcp="Using daily closes of the S&P 500 and gold futures, how did both move from 9 October 2007 to 9 March 2009, from 19 February 2020 to 23 March 2020 and from 3 January 2022 to 12 October 2022?" %}

**After Lehman Brothers failed in September 2008, gold first jumped and then lost more than a fifth by mid-November, almost as much as the S&P 500 in the same weeks.** From the failure to the low that November, gold ended only 2% lower while shares lost 40%, so it did keep its value in Baur and Lucey's sense. It gave no protection in the sharpest weeks, though, and by mid-November it was almost a third below its high of March 2008. Its gain over the whole bear market came in the months after.

In 2020 gold fell by about 12% in the three weeks after its February high, while the pandemic spread and investors sold whatever they could to raise dollars. It had made all of that back by early April, but someone who held gold to pay for losses elsewhere had to sell it at the low too. In 2022 it fell by a fifth between March, when the Fed began to raise rates, and September.

Taking every day since 2006, on the worst one in a hundred days for the S&P 500, gold rose on fewer than half. In a panic investors sell what is easy to sell, and gold is one of those things.

## Where It Misleads: Four of Seven Rests on Old Rules

The strongest result is also the least representative. In 1973-74, during the oil embargo and the first years after the dollar left gold, the price more than doubled while the S&P 500 lost almost half. But private US citizens could not legally own gold bullion until the last day of 1974.[^law] The price had only just been freed from its official level after decades, and my reading is that much of the gain was gold catching up with that, more than a flight from shares. Without that episode, gold rose in three of the six bear markets that remain.

Where the line is drawn matters less. The S&P 500 also fell by between 15% and 20% from a record close four times: in 1990, around Iraq's invasion of Kuwait, in 1998, during the Russian default, at the end of 2018, and in the spring of 2025, after the US announced broad new import tariffs. Gold rose in three of those four, so with a 15% line it rose in seven of 11 falls, close to the same share. The month-by-month test from 1975, after the ban ended, gives the same verdict: gold did slightly better in the worst months for shares than in other months, by a margin that could be chance.

The measure of gold is a monthly average, while the S&P 500's falls are measured from close to close. Where daily gold prices exist, this changes little: in 2020 gold was 3% lower between the two days and flat between the two months. It matters more for how deep a fall looks than for which way gold went.

## What This Means for a Portfolio

The textbook claim holds for gold: an asset that doesn't move with shares lowers the risk of a portfolio. A portfolio with a tenth in gold and the rest in the S&P 500, rebalanced every month, lost less than shares alone in six of the seven bear markets:

{% capture code_mix %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
shiller = economics.get_shiller_stock_market_data().astype(float)

total_return = shiller["Real Total Return Price"] * shiller["Consumer Price Index"]
monthly = pd.DataFrame({"Shares": total_return.pct_change(), "Gold": gold.pct_change()}).loc["1971-09":"2025-12"].dropna()

# shares alone and 90% shares with 10% gold, rebalanced every month
portfolios = {"S&P 500": monthly["Shares"], "90% S&P 500, 10% gold": 0.9 * monthly["Shares"] + 0.1 * monthly["Gold"]}
for name, returns in portfolios.items():
    level = (1 + returns).cumprod()
    drawdown = level / level.cummax() - 1
    per_year = level.iloc[-1] ** (12 / len(returns)) - 1
    print(name, round(per_year, 4), round(returns.std() * np.sqrt(12), 4), round(drawdown.min(), 3))

# each portfolio from the month of the S&P 500's record to the month of its low, bear markets of 20% or more
bears = [("1973-01", "1974-10"), ("1980-11", "1982-08"), ("1987-08", "1987-12"), ("2000-03", "2002-10"), ("2007-10", "2009-03"), ("2020-02", "2020-03"), ("2022-01", "2022-10")]
levels = pd.DataFrame({name: (1 + returns).cumprod() for name, returns in portfolios.items()})
print(pd.DataFrame({first: levels.loc[last] / levels.loc[first] - 1 for first, last in bears}).T.round(3))
```
{% endcapture %}
{% include ft-chart.html id="gcr-mix" src="/assets/data/article-charts.json" label="Change in the S&P 500 alone and in 90% S&P 500 with 10% gold in each bear market since 1971, and their fall from the previous high" code=code_mix mcp="Using Shiller's S&P 500 total return and the World Bank gold price from September 1971 to December 2025, what were the yearly return, volatility and largest fall of the S&P 500 alone and of 90 percent S&P 500 with 10 percent gold rebalanced monthly?" %}

**With a tenth in gold, the worst fall was 44% instead of 49%, and the return stayed at about 11% a year.** Swings were smaller too. The portfolio fell more than shares alone only in 1980-82, when gold lost more than shares did. Measured from 1975, after the ban ended, the gold holding cost a little under half a point of return a year for the same lower risk.

For a professional, the data supports gold as a diversifier, not as crash insurance. It moved independently of shares for half a century, which is what lowers the risk of a portfolio, and it held up in the long, slow bear markets of 2000-02 and 2007-09. But it fell when rising rates drove the crash, and it was sold in the panic weeks when cash was needed. A portfolio that has to pay out in the first weeks of a crash can't count on gold for that. Treasuries gained in six of the seven bear markets, and in 2022, the one where they failed, gold lost value too, only less. [Gold's record against inflation](/articles/gold-inflation-hedge) points the same way: it kept its value over the long run, and was unreliable in any one episode.

[^bl]: [Dirk G. Baur and Brian M. Lucey, Is Gold a Hedge or a Safe Haven? An Analysis of Stocks, Bonds and Gold, The Financial Review, 2010](https://doi.org/10.1111/j.1540-6288.2010.00244.x){:target="_blank"}
[^law]: [Public Law 93-373, 14 August 1974, which allowed US citizens to own gold from 31 December 1974](https://www.govinfo.gov/content/pkg/STATUTE-88/pdf/STATUTE-88-Pg445.pdf){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly gold price (Commodity Price Data, The Pink Sheet, US dollars per troy ounce), Robert Shiller's monthly US stock market data (S&P 500 price, dividends, consumer prices and the 10-year Treasury yield), and daily closes of the S&P 500 index from 1970 and of gold futures (GCUSD) from August 2006 via FinancialModelingPrep, all to 31 December 2025.

**How the series is built:** the World Bank and Shiller series are averages over each month. The S&P 500's bear markets use daily closes of the price index, without dividends. The 10-year Treasury is a bond bought at par at Shiller's long interest rate, sold a month later at the new rate and rolled over, with its interest.

**What I did to it:** a bear market runs from a record close of the S&P 500 to the lowest close before the next record, with a fall of at least 20% (15% for the check). Gold and bonds are measured from the month of the record to the month of the low. For the test by month, I sorted the 652 months from September 1971 to December 2025 into ten groups by the S&P 500's total return and averaged gold's monthly change in each group. Gold rose 1.3% in the average month of the worst group and 0.8% in all months, a t-value of 0.7 for the difference; the correlation of the monthly changes is 0.00. The portfolio holds 90% S&P 500 with dividends and 10% gold, rebalanced every month, before costs and taxes.

**Limits:** seven bear markets are few. Monthly averages smooth falls within a month, so the worst falls are smaller than on daily closes (49% instead of 57% for 2007-09). Gold futures and US shares close at different times of the day. Gold could not be owned privately in the US before 1975, and before August 1971 its price was fixed, so the test can't go further back.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the World Bank's commodity prices, Shiller's data and daily prices ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Dirk G. Baur and Thomas K. McDermott, [Is Gold a Safe Haven? International Evidence](https://doi.org/10.1016/j.jbankfin.2009.12.008){:target="_blank"} (Journal of Banking & Finance, 2010), which finds gold a safe haven for US and major European shares but not for Australia, Canada, Japan or large emerging markets. Claude B. Erb and Campbell R. Harvey, [The Golden Dilemma](https://www.nber.org/papers/w18706){:target="_blank"} (Financial Analysts Journal, 2013), on gold as an unreliable inflation hedge over practical horizons. [Does diversification still work in a crash?](/articles/diversification-in-a-crash), on how share markets move together when they fall.

{% include ft-charts-script.html %}
