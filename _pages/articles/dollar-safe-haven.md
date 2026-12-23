---
title: "Does the Dollar Rise When Stock Markets Fall?"
seo_title: "The Dollar as a Safe Haven: Every US Bear Market Since 1971"
date: 2032-11-30 15:00:00 +0100
last_modified_at: 2033-09-06
permalink: /articles/dollar-safe-haven
excerpt: "The dollar rose in most US bear markets since 1971, but only since 2008 has it reliably gained in the worst months for US shares."
description: "Is the dollar a safe haven? The dollar index rose in five of seven US bear markets from 1971 to 2025, but only since 2008 has it risen on average in the worst months for shares."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "When markets panic, the world is said to run to the dollar. Half a century of US bear markets shows when that held, and against which currencies it did not."
key_points:
  - "The dollar rose in five of the seven US bear markets since 1971. Its two largest gains came in years of high US interest rates, 1980-82 and 2022."
  - "Before 2008 the dollar did nothing special in the worst months for US shares. Since 2008 it has risen in those months, by about 2% on average."
  - "It was no refuge against the yen in 2007-09, and it fell with US shares in the tariff sell-off of spring 2025. A hedge that counts on it rising in the next crash relies on the behaviour of one period."
cover:
  image: /assets/images/articles/dollar-safe-haven/cover.jpg
  alt: "A Dutch warship under full sail coming into a sheltered roadstead under clearing storm clouds, with people gathered on the shore."
  credit: "Ludolf Bakhuizen, Dutch Ships in the Roadstead of Texel, 1671, Rijksmuseum, public domain (via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Dutch_ships_in_the_roadstead_of_Texel_(the_%27Gouden_Leeuw%27_of_Cornelis_Tromp_in_the_center)(Ludolf_Backhuysen,_1671).jpg"
  position: "50% 55%"
  creator: "Ludolf Bakhuizen"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In nine trading days in March 2020, while the pandemic shut down much of the world economy and the S&P 500 lost about a sixth of its value, the US dollar index, which measures the dollar against other major currencies, rose 8%. Investors everywhere sold what they could to get hold of dollars.

Does the dollar rise when stock markets fall? In most of the large falls of US shares since 1971 it did. But only since the financial crisis of 2008 has it done so reliably: before that, the dollar did nothing special in the worst months for shares. That matters for anyone who holds US shares from abroad, because a rising dollar softens the fall they see in their own currency. I use the ICE US Dollar Index and the S&P 500 from 1971, and the Bank for International Settlements' daily exchange rates, all to December 2025.

## The Dollar Rose in Most US Bear Markets

The textbook idea is that the world's reserve currency gains when markets panic. Matteo Maggiori built a model of this in 2017: the country with the deepest financial system takes on more of the world's risk in good times, and its currency "emerges as the reserve currency because it appreciates during crises, thus providing a good hedge".[^mag] For the dollar, that means it should rise when share prices fall around the world.

The dollar index measures the dollar against six currencies, and the euro makes up more than half of it.[^ice] A bear market here is a fall of the S&P 500 of at least 20% from a record close to its lowest point. There have been seven since 1971, and in most of them the dollar went up:

{% capture code_bears %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["DX-Y.NYB", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1970-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5]
spx, dollar = close["^GSPC"].dropna(), close["DX-Y.NYB"].dropna()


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
        rows[f"{peak.date()} to {low.date()}"] = {
            "S&P 500": spx[low] / spx[peak] - 1,
            "Dollar index": dollar.loc[:low].iloc[-1] / dollar.loc[:peak].iloc[-1] - 1,
        }
    return pd.DataFrame(rows).T


print(table(0.20).round(3))
print(table(0.15).round(3))

# 1973-74: from the record to the float of March 1973, and from the float to the low
print(dollar.loc["1973-03-19"] / dollar.loc["1973-01-11"] - 1, dollar.loc["1974-10-03"] / dollar.loc["1973-03-19"] - 1)
```
{% endcapture %}
{% include ft-chart.html id="dsh-bears" src="/assets/data/article-charts.json" label="Change in the dollar index and the S&P 500 in each US bear market since 1971" code=code_bears mcp="Using daily closes of the ICE US Dollar Index (DX-Y.NYB) and the S&P 500 from 1971 to 31 December 2025, how much did the dollar index rise or fall in each fall of 20 percent or more in the S&P 500, from the record close to the lowest close?" %}

**The dollar rose in five of the seven bear markets, but two of those gains were small.** Those were 2000-02, after the dot-com bubble burst, and 2020, when it ended only a little higher than where it started.

The two largest gains, about a third in 1980-82 and almost a fifth in 2022, came in years of high US interest rates. In 1980-82 Paul Volcker's Federal Reserve pushed rates up to break inflation, and in 2022 it raised them faster than at any time since the early 1980s. High rates draw money into dollars whatever shares are doing, so my reading is that these two gains say more about the Fed than about a flight to safety.

The two losses came when the dollar itself was the problem. In early 1973 it was devalued and then left to float. In 1987 it had been falling for two years, since the largest economies agreed in the Plaza Accord of 1985 to push it down, and it kept falling through the crash of October 1987. Smaller falls of US shares tell a less tidy story: in four falls of between 15% and 20%, the dollar went down in three. The last of those was in the spring of 2025, after the US announced broad new import tariffs.

## Month by Month, the Dollar Has Moved Against Shares Most Strongly Since 2008

Seven bear markets are few, so a broader test looks at every month since 1971. One measure is the correlation, which shows how closely two series move together: 0 means no link at all and -1 means they always move in opposite directions. Measured over the five years before each date, the correlation of the dollar with US shares fell far below zero after the financial crisis:

{% capture code_corr %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["DX-Y.NYB", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1970-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5]

monthly = close[["^GSPC", "DX-Y.NYB"]].resample("ME").last().pct_change().loc["1971-09":"2025-12"].dropna()
monthly.columns = ["S&P 500", "Dollar index"]

# the correlation of the monthly changes over rolling five-year windows
rolling = monthly["S&P 500"].rolling(60).corr(monthly["Dollar index"]).dropna()
print(rolling.resample("YE").last().round(2))

# the dollar in each tenth of months for the S&P 500, before and after 2008
for start, end in [("1971-09", "2007-12"), ("2008-01", "2025-12")]:
    part = monthly.loc[start:end].copy()
    part["Tenth"] = pd.qcut(part["S&P 500"], 10, labels=False) + 1
    print(start, end, part.groupby("Tenth")["Dollar index"].mean().round(4).tolist(), part["Dollar index"].mean().round(4))
```
{% endcapture %}
{% include ft-chart.html id="dsh-corr" src="/assets/data/article-charts.json" label="Rolling five-year correlation of the dollar index with the S&P 500, and the dollar by tenth of months for US shares" code=code_corr mcp="Using monthly closes of the ICE US Dollar Index (DX-Y.NYB) and the S&P 500 from September 1971 to December 2025, what was the correlation of their monthly changes over rolling five-year windows, and how much did the dollar index change on average in the worst tenth of months for the S&P 500 before and after 2008?" %}

**Since 2008, in the tenth of months in which US shares did worst, the dollar rose by about 2% on average, a gain too large to be chance.** Before 2008 it did nothing special in those months.

Two caveats soften this. I chose the split at 2008 after looking at the data, so it makes the change look sharper than it was. And the link has come and gone before: from the late 1970s to the mid-1980s the correlation was also below zero, though less far than after 2008, and in the 1990s there was little or no link.

My reading of the change is that after 2008 far more of the world borrowed in dollars, so a panic anywhere became a scramble for dollars to pay those debts. The data shows the change in behaviour, not its cause.

## In the Panic Weeks the World Wanted Dollars

The sharpest moves came in the weeks when markets broke down. In 2008 and again in 2020 the dollar first drifted, and then jumped when the scramble for cash began:

{% capture code_daily %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["DX-Y.NYB", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"]
close.index = pd.to_datetime(close.index.astype(str))
close = close[close.index.dayofweek < 5].ffill()

# each bear market since 2007, from the S&P 500's record close = 100; 2020 runs to the end of April
for start, end in [("2007-10-09", "2009-03-09"), ("2020-02-19", "2020-04-30"), ("2022-01-03", "2022-10-12")]:
    window = close.loc[start:end]
    print((window / window.iloc[0] * 100).round(1).iloc[[0, -1]])

# the dollar's rise from its 2008 low to its high, after Lehman Brothers failed, and in March 2020
dollar, spx = close["DX-Y.NYB"], close["^GSPC"]
print(dollar.loc["2008-11-21"] / dollar.loc["2008-04-22"] - 1, dollar.loc["2008-11-20"] / dollar.loc["2008-09-12"] - 1, spx.loc["2008-11-20"] / spx.loc["2008-09-12"] - 1)
print(dollar.loc["2020-03-20"] / dollar.loc["2020-03-09"] - 1, spx.loc["2020-03-20"] / spx.loc["2020-03-09"] - 1)
```
{% endcapture %}
{% include ft-chart.html id="dsh-daily" src="/assets/data/article-charts.json" label="The dollar index and the S&P 500 day by day in the bear markets of 2007-09, 2020 and 2022" code=code_daily mcp="Using daily closes of the ICE US Dollar Index (DX-Y.NYB) and the S&P 500, how did both move from 9 October 2007 to 9 March 2009, from 19 February 2020 to 30 April 2020 and from 3 January 2022 to 12 October 2022?" %}

**After Lehman Brothers failed in September 2008, the dollar rose about a tenth in two months while US shares lost two fifths.** Until that summer the dollar had been weak, after falling that spring to the lowest level in the index's history. My reading is that the turn came as the crisis spread from US housing to banks around the world, which had borrowed dollars and found it ever harder to renew those loans.

March 2020 brought the same scramble, only faster. The dollar index rose 8% in nine trading days and peaked the day after the Federal Reserve opened dollar swap lines with nine more central banks, so that they could lend dollars to their own banks.[^fed] Within a week it had given back about half of that gain.

In 2022 there was no such jump. The dollar climbed steadily from March, when the Fed began to raise rates, so it looks more like another year of rising US rates than a panic.

## The Dollar Was Safe Against Some Currencies Only

The dollar index is mostly a measure against Europe's currencies and the yen. Currency by currency, the dollar was a refuge from some currencies and not from others:

{% capture code_fx %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2007-01-01", end_date="2025-12-31")

# units of each currency per US dollar, daily, from the Bank for International Settlements
rates = economics.get_exchange_rates(countries=["Japan", "Switzerland", "Germany", "United Kingdom", "Australia", "South Korea", "Mexico"])
rates = rates.astype(float).ffill()

# the dollar's change against each currency from the S&P 500's record close to its lowest close
for start, end in [("2007-10-09", "2009-03-09"), ("2020-02-19", "2020-03-23"), ("2022-01-03", "2022-10-12")]:
    print(start, end, (rates.loc[end] / rates.loc[start] - 1).round(3).to_dict())
```
{% endcapture %}
{% include ft-chart.html id="dsh-fx" src="/assets/data/article-charts.json" label="Change of the dollar against the yen, Swiss franc, euro, pound, Australian dollar, Korean won and Mexican peso in the US bear markets of 2007-09, 2020 and 2022" code=code_fx mcp="Using the Bank for International Settlements daily exchange rates per US dollar, how much did the dollar rise or fall against the yen, Swiss franc, euro, pound, Australian dollar, Korean won and Mexican peso from 9 October 2007 to 9 March 2009, from 19 February to 23 March 2020 and from 3 January to 12 October 2022?" %}

**In 2007-09 the dollar gained about 70% against the Korean won, but it lost about 16% against the yen.** It was a refuge from the currencies of countries that depend on foreign money, such as Korea, Mexico and Australia. Against the yen and the Swiss franc it was not: in that crash those two were the havens, as Angelo Ranaldo and Paul Söderlind had found for crises from 1993 to 2008.[^rs] Only in 2022, when the fall came from rising US rates, did the dollar gain against the yen and the franc as well.

## What This Means for a Currency Hedge

In the three bear markets since 2007 the dollar gained while shares fell, as Maggiori's model predicts. For an investor outside the US who owns US shares without a currency hedge (a contract that takes out the exchange rate risk), that rise softens the fall. Measured in euros (before 1999, in Deutschmarks), the S&P 500 lost clearly less than in dollars in three of the seven bear markets:

{% capture code_eur %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1970-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance")

# euros per dollar; before 1999 the Deutschmark rate converted at 1.95583 to the euro
euro = economics.get_exchange_rates(countries="Germany")["Germany"].astype(float)
spx = toolkit.get_historical_data()["Close"]
euro.index, spx.index = pd.to_datetime(euro.index.astype(str)), pd.to_datetime(spx.index.astype(str))

in_euros = spx * euro.reindex(spx.index).ffill()
bears = [("1973-01-11", "1974-10-03"), ("1980-11-28", "1982-08-12"), ("1987-08-25", "1987-12-04"), ("2000-03-24", "2002-10-09"), ("2007-10-09", "2009-03-09"), ("2020-02-19", "2020-03-23"), ("2022-01-03", "2022-10-12")]
print(pd.DataFrame({peak: {"In dollars": spx.loc[low] / spx.loc[peak] - 1, "In euros": in_euros.loc[low] / in_euros.loc[peak] - 1} for peak, low in bears}).T.round(3))
```
{% endcapture %}
{% include ft-chart.html id="dsh-eur" src="/assets/data/article-charts.json" label="Change in the S&P 500 in dollars and in euros in each US bear market since 1971" code=code_eur mcp="Using daily S&P 500 closes and the Bank for International Settlements rate of euros per US dollar, how much did the S&P 500 fall in dollars and in euros in each fall of 20 percent or more since 1971?" %}

**In euros, the S&P 500 lost about half as much as in dollars in the 2022 bear market.** In 1980-82 the dollar's rise made up for almost all of the fall. But in 1973-74 and 1987 a German investor lost more than an American one, and in 2000-02 and 2020 the currency made little difference.

Since 2008 the dollar has worked as a safe haven: it rose in bad months for shares, most of all in the panic weeks when the world needed dollars to pay its debts. Before 2008 it didn't, and in the spring of 2025 it fell with US shares. A hedging policy that counts on the dollar to rise in the next crash is relying on the behaviour of one period. [Gold's record in the same bear markets](/articles/gold-stock-market-crashes) points the same way: a diversifier that helped in most crashes, without paying out in every one.

[^mag]: [Matteo Maggiori, Financial Intermediation, International Risk Sharing, and Reserve Currencies, American Economic Review, 2017](https://doi.org/10.1257/aer.20130479){:target="_blank"}
[^ice]: [ICE Futures U.S., US Dollar Index (USDX) brochure](https://www.ice.com/publicdocs/ICE_USDX_Brochure.pdf){:target="_blank"}
[^rs]: [Angelo Ranaldo and Paul Söderlind, Safe Haven Currencies, Review of Finance, 2010](https://doi.org/10.1093/rof/rfq007){:target="_blank"}
[^fed]: [Federal Reserve, press release of 19 March 2020 on temporary US dollar liquidity arrangements with nine central banks](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200319b.htm){:target="_blank"}

### Data and method

**Source:** daily closes of the ICE US Dollar Index (DX-Y.NYB) from January 1971 and of the S&P 500 index from 1970, both via Yahoo Finance, and the Bank for International Settlements' daily exchange rates per US dollar for the yen, Swiss franc, euro (Deutschmark before 1999), pound, Australian dollar, Korean won and Mexican peso, all to 31 December 2025.

**How the series is built:** the dollar index is a weighted average of the dollar against six currencies, with the euro at 57.6%; a rise means the dollar gained. The S&P 500 is the price index without dividends. Weekend rows that the price history carries forward are dropped.

**What I did to it:** a bear market runs from a record close of the S&P 500 to the lowest close before the next record, with a fall of at least 20% (15% for the check), and the dollar is measured between the closes of the same two days. For the test by month, I sorted the months by the S&P 500's change into ten groups and averaged the dollar index's monthly change in each, separately for September 1971 to December 2007 (436 months) and January 2008 to December 2025 (216 months). The worst tenth against the other months gives a t-value of 2.9 after 2008, -0.1 before and 1.9 over the whole period; the correlation of the monthly changes is -0.46 after 2008 and -0.01 before. The S&P 500 in euros uses the daily rate of euros per dollar, with the Deutschmark converted at 1.95583 before 1999.

**Limits:** seven bear markets are few, and the split at 2008 was chosen after looking at the data. The dollar index leaves out the currencies of China, Mexico, Korea and other large trading partners, and against those the dollar rose far more in the crashes since 2007 than the index shows. Rates of the peso and the won were managed or pegged for parts of the period, so they are only compared after 2007.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads daily prices and the Bank for International Settlements' exchange rates ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Hanno Lustig, Nikolai Roussanov and Adrien Verdelhan, [Countercyclical Currency Risk Premia](https://doi.org/10.1016/j.jfineco.2013.12.005){:target="_blank"} (Journal of Financial Economics, 2014), on why the return of holding foreign currencies against the dollar rises and falls with the US business cycle. John Y. Campbell, Karine Serfaty-de Medeiros and Luis M. Viceira, [Global Currency Hedging](https://doi.org/10.1111/j.1540-6261.2009.01524.x){:target="_blank"} (Journal of Finance, 2010), which finds that from 1975 to 2005 the US dollar, the euro and the Swiss franc moved against world share markets, and works out what that means for an equity investor's currency hedge. [Does diversification work in a crash?](/articles/diversification-in-a-crash), on how share markets move together when they fall.

{% include ft-charts-script.html %}
