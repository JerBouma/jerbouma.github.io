---
title: "Japan's Long Bear Market: Bonds Kept Pace for 36 Years"
seo_title: "Japan's Long Bear Market: Shares Against Bonds From 1989"
date: 2038-11-09 15:00:00 +0100
last_modified_at: 2038-11-09
permalink: /articles/japan-long-bear-market
excerpt: "Bought at the end of 1989, Japanese shares with dividends needed almost 28 years to get the money back, and after 36 years had earned no more than government bonds. A saver who bought every month came out far ahead."
description: "Japan's long bear market tested: from the 1989 peak, shares with dividends took 28 years to recover and earned no more than bonds in 36, while a monthly saver made 6.6% a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Shares should beat bonds if you can wait long enough. In the late 1980s Japanese shares were priced at more than 50 times their earnings, and I followed what waiting did for a buyer at the end of 1989."
key_points:
  - "Bought at the end of 1989, the broad Japanese market got the money back after almost 28 years with dividends, against more than 35 years on prices alone."
  - "After 36 years, 100 yen in shares had become about 249 yen, no more than in government bonds: about 243 yen in a ten-year bond and about 338 yen on a second series of bond returns."
  - "A saver who put in the same amount every month from 1990 earned 6.6% a year in shares, against 0.9% in bonds, but in most months until early 2013 the account was worth less than the money paid in."
cover:
  image: /assets/images/articles/japan-long-bear-market/cover.jpg
  alt: "A Japanese woodblock print of a wooden arched bridge at dawn, with porters carrying two large red boxes across it and fish sellers with baskets on poles walking in front."
  credit: "Nihonbashi: Morning Scene, from The Fifty-three Stations of the Tōkaidō, Utagawa Hiroshige, 1833 to 1834, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Hiroshige01_nihonbashi.jpg"
  position: "50% 55%"
  creator: "Utagawa Hiroshige"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Friday 29 December 1989, the last trading day of the year, the Nikkei 225 closed at 38,916. It was a record for Japan's best-known stock index. A year earlier, Japanese shares had been priced at about 54 times their reported earnings.[^fp] Kenneth French and James Poterba showed that Japanese accounting explained part of that, but even on American accounting rules Japanese shares were far more expensive than American ones.

Does a long enough wait make up for buying at such a price? In Japan it gave the money back, but it did not beat bonds. With dividends, a buyer at the end of 1989 got the money back after almost 28 years, and after 36 years had earned about as much as in a ten-year government bond and clearly less than on a second series of bond returns. The textbook view is that shares beat bonds over long periods, and across many markets and starting dates they usually have. This test covers one market from one of its most expensive days, with Kenneth French's index of Japanese shares, the Nikkei 225 and two series of Japanese government bond returns from the end of 1989 to December 2025.

## Shares Should Beat Bonds Over Time

The case for holding shares for the long run is that they pay more than bonds on average, and that a long enough wait smooths out the bad years in between. Over 20 or 30 years, the reasoning goes, the extra return adds up to far more than any single crash can take away. Paul Samuelson objected to this in 1963, and across 16 markets since 1871 about one in eight twenty-year periods [still lost money after inflation](/articles/time-diversification). Aizhan Anarkulova, Scott Cederburg and Michael O'Doherty reached a similar conclusion in 2022 with a larger sample of developed markets.

Japan at the end of 1989 is the best-known of those bad periods. It also had everything against it at the start. Shares and land had risen for years on [cheap credit after the Plaza Accord](/articles/japan-bubble-economy-1989), and the Bank of Japan had just started raising its rate. So this is a test of the long run from about the worst starting point one could pick.

## Dividends Cut Years Off the Wait

The Nikkei 225 is a price index: it follows the share prices of 225 large companies and leaves out the dividends they pay. That matters a lot in a market that goes nowhere for decades, because the dividends keep coming in the meantime. The broad market without dividends came back even later than the Nikkei did:

{% capture code_wait %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
nikkei = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna().astype(float)

# Kenneth French's value-weighted index of Japanese shares, monthly returns in yen with dividends
japan = toolkit.performance.get_fama_and_french_country_returns(currency="local")["Japan"].loc["1990-01":"2025-12"]

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
broad = economics.get_share_prices(countries="Japan", period="monthly")["Japan"].dropna()

# consumer prices: the OECD's monthly series to 2021, chained to the Statistics Bureau's series from 2015
older = economics.get_consumer_price_index(countries="Japan", oecd_source=True, period="monthly")["Japan"].dropna()
newer = economics.get_consumer_price_index(countries="Japan", period="monthly")["Japan"].dropna()
cpi = pd.concat([older.loc[:"2014-12"], newer * (older.loc["2015-01":"2021-06"] / newer.loc["2015-01":"2021-06"]).mean()])

period = pd.period_range("1989-12", "2025-12", freq="M")
nikkei_month = nikkei.groupby(nikkei.index.asfreq("M")).last().reindex(period)
with_dividends = pd.concat([pd.Series([1.0], index=[period[0]]), (1 + japan).cumprod()])

# everything at the end of December 1989 = 100
wait = pd.DataFrame({
    "Nikkei 225": nikkei_month / nikkei_month.iloc[0] * 100,
    "Broad market, price only": broad.reindex(period) / broad.loc["1989-12"] * 100,
    "Broad market, with dividends": with_dividends * 100,
})
after_inflation = wait[["Nikkei 225", "Broad market, with dividends"]].div(cpi.reindex(period) / cpi.loc["1989-12"], axis=0)

later = nikkei.loc["1990-01-01":]
nikkei_back = later[later > nikkei.loc["1989-12-29"]].index[0]
dividends_back = wait.index[(wait.index > "1990-12") & (wait["Broad market, with dividends"] >= 100)][0]
```
{% endcapture %}
{% include ft-chart.html id="jlb-wait" src="/assets/data/article-charts.json" label="Japanese shares from the end of 1989 to December 2025: the Nikkei 225, a broad price index and the broad market with dividends, in yen and after inflation" code=code_wait mcp="What was the month-end close of the Nikkei 225 ^N225 from December 1989 to December 2025, with no benchmark, as a share of its close of 29 December 1989, and on which day did it first close above that close? Next to it, the OECD share price index of Japan over the same months, as a share of its level in December 1989." %}

**With dividends reinvested, Japanese shares were back at their level of the end of 1989 in September 2017, almost 28 years later.**

On prices alone the Nikkei 225 needed 34 years, until February 2024, and the broad price index even longer. By the end of 2025, 100 yen in the broad market had become about 119 yen on prices and about 249 yen with dividends. So about half of what a buyer of 1989 ended up with came from dividends, paid out and reinvested year after year while prices went nowhere.

Even the shorter wait did not hold at once. The market slipped below its old level several times after 2017, last in the sell-off of early 2020, when the pandemic spread, and was above it for good only from the spring of that year. Consumer prices rose by about 29% over the whole period, with years of falling prices in between. That was enough to take away the Nikkei's whole gain: after inflation, the Nikkei on its own ended about where it started.

## Bonds Led Almost the Whole Way

A buyer who waits 28 years to get the money back has also given up what the money could have earned elsewhere. For a Japanese investor in 1989 the obvious alternative was a ten-year government bond, which yielded 5.5% at the end of that year. I follow 100 yen in shares with dividends and 100 yen in such a bond, bought at the yield of each month and rolled over every month, with the interest reinvested:

{% capture code_bonds %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
japan = toolkit.performance.get_fama_and_french_country_returns(currency="local")["Japan"].loc["1990-01":"2025-12"]

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")
rate = economics.get_long_term_interest_rate(countries="Japan", period="monthly")["Japan"].dropna()

# a ten-year bond bought at par at each month's yield and sold a month later at the next month's yield
before, left = rate.shift(1), 119
discount = (1 + rate / 12) ** -left
annuity = ((1 - discount) / (rate / 12)).where(rate != 0, left)  # a yield of exactly zero takes the limit
bond = (before / 12 * annuity + discount + before / 12 - 1).loc["1990-01":"2025-12"]

value = pd.DataFrame({"Shares with dividends": (1 + japan).cumprod(), "Ten-year government bond": (1 + bond).cumprod()}) * 100
per_year = (value.iloc[-1] / 100) ** (1 / 36) - 1
months_shares_ahead = (value["Shares with dividends"] >= value["Ten-year government bond"]).sum()

# the second bond series: the Macrohistory Database's yearly bond returns to 2020, then the ten-year bond
macrohistory = economics.get_long_run_asset_returns(asset_class="bonds", countries="Japan", accept_licence=True)["Japan"].astype(float)
macrohistory.index = macrohistory.index.astype(str)
bond_years = (1 + bond).groupby(bond.index.year).prod() - 1
bond_years.index = bond_years.index.astype(str)
second_series = 100 * (1 + pd.concat([macrohistory.loc["1990":"2020"], bond_years.loc["2021":"2025"]])).cumprod()
```
{% endcapture %}
{% include ft-chart.html id="jlb-bonds" src="/assets/data/article-charts.json" label="Value of 100 yen in Japanese shares with dividends and in Japanese government bonds from the end of 1989 to December 2025, on two bond series, and the ten-year yield" code=code_bonds mcp="What were the yearly total returns of Japanese government bonds in the Jordà-Schularick-Taylor long-run asset returns from 1990 to 2020, and their compound return a year, next to the monthly long-term interest rate of Japan from December 1989 to December 2025, with its level in December 1989, its lowest month and its level in December 2025?" %}

**After 36 years, 100 yen in Japanese shares had become about 249 yen and 100 yen in the bond about 243 yen, roughly 2.5% a year for both.**

For almost the whole time the bond was ahead, and by far. At the low point in the spring of 2003, when Japan's banks were still struggling with their bad loans, the shares were worth about a third of what had been paid for them, while the bond had more than doubled. Shares drew level with the ten-year bond only in the last few months of 2025.

The bond did so well because its yield fell for a quarter of a century, from 5.5% to below zero in 2016, and a falling yield raises the price of a bond that already exists. The rise in yields after 2022 took part of that back.

How close the two ended depends on the bond. The ten-year bond here is built from monthly yields, and the yearly returns of Japanese government bonds in the Jordà-Schularick-Taylor Macrohistory Database, which end in 2020, are about a percentage point a year higher. With those returns to 2020 and the ten-year bond after that, in the third tab, 100 yen in bonds became about 338 yen, against 249 yen in shares. So a buyer of 1989 earned at best as much in shares as in bonds, with far larger swings along the way, and on the second series clearly less.

## A Monthly Saver Came Out Far Ahead

Few people put all their money into the market on one day. Someone saving for a pension puts in a part of each salary, so most of the money goes in later, at other prices. I follow a saver who put 10,000 yen into Japanese shares at the start of every month from January 1990, against one who put the same into the bond:

{% capture code_saver %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
japan = toolkit.performance.get_fama_and_french_country_returns(currency="local")["Japan"].loc["1990-01":"2025-12"]

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")
rate = economics.get_long_term_interest_rate(countries="Japan", period="monthly")["Japan"].dropna()

before, left = rate.shift(1), 119
discount = (1 + rate / 12) ** -left
annuity = ((1 - discount) / (rate / 12)).where(rate != 0, left)
bond = (before / 12 * annuity + discount + before / 12 - 1).loc["1990-01":"2025-12"]


def saver(returns, amount=10_000):
    """Value at each month end of paying the same amount in at the start of every month."""
    value, values = 0.0, []
    for month_return in returns:
        value = (value + amount) * (1 + month_return)
        values.append(value)
    return pd.Series(values, index=returns.index)


plan = pd.DataFrame({
    "Shares with dividends": saver(japan),
    "Ten-year government bond": saver(bond),
    "Paid in": pd.Series(range(1, len(japan) + 1), index=japan.index) * 10_000,
}) / 1_000_000  # million yen

last_month_below = plan.index[plan["Shares with dividends"] < plan["Paid in"]][-1]
```
{% endcapture %}
{% include ft-chart.html id="jlb-saver" src="/assets/data/article-charts.json" label="Value of 10,000 yen paid in every month from January 1990 into Japanese shares with dividends or a ten-year Japanese government bond, against the amount paid in, to December 2025" code=code_saver mcp="Using Kenneth French's market return of Japan in yen with dividends, what would 10,000 yen put in at the start of every month from January 1990 to December 2025 have been worth at the end of December 2025, and in which month was it last worth less than the money paid in?" %}

**By the end of 2025 the saver in shares had about 16.7 million yen for the 4.3 million paid in, against about 5.1 million in the bond.**

That is a return of about 6.6% a year on the money as it went in, against 0.9% for the bond. The saver in shares bought for years at low prices, in the long fall to 2003 and again in the financial crisis of 2008, and those cheap purchases paid off when the market rose from the end of 2012. The bond saver had the opposite problem: the ten-year yield was below 2% in about three quarters of those months, so most payments earned little.

That does not make buying every month a better way to invest a sum that is already there. Spreading a sum over time has usually [earned less than investing it at once](/articles/dollar-cost-averaging-vs-lump-sum), because shares go up more often than they go down. The saver here simply had no money to invest in 1989, and the long fall after it was a good time to start. Next to that, the saver in shares had to sit through a lot: in most months of the first 23 years the account was worth less than the money paid in, and it stayed above that amount only from early 2013.

## The End Date Decides the Verdict

A test over 36 years sounds like it should settle the question, but in Japan the answer depends on when you stop counting. Shares made up almost all of their ground in the last 13 years, after Shinzo Abe came to power at the end of 2012 with a plan to end falling prices. The return a year from the end of 1989 to each later year shows how long shares were behind:

{% capture code_dates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
japan = toolkit.performance.get_fama_and_french_country_returns(currency="local")["Japan"].loc["1990-01":"2025-12"]

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")
rate = economics.get_long_term_interest_rate(countries="Japan", period="monthly")["Japan"].dropna()

before, left = rate.shift(1), 119
discount = (1 + rate / 12) ** -left
annuity = ((1 - discount) / (rate / 12)).where(rate != 0, left)
bond = (before / 12 * annuity + discount + before / 12 - 1).loc["1990-01":"2025-12"]

returns = pd.DataFrame({"Shares with dividends": japan, "Ten-year government bond": bond})


def return_a_year(part):
    return (1 + part).prod() ** (12 / len(part)) - 1


# bought at the end of 1989, sold at the end of each year from 1992 to 2025
by_end_year = pd.DataFrame({year: return_a_year(returns.loc[:f"{year}-12"]) for year in range(1992, 2026)}).T

# bought at the end of each year from 1989 to 2015, sold at the end of 2025
by_start_year = pd.DataFrame({year: return_a_year(returns.loc[f"{year + 1}-01":]) for year in range(1989, 2016)}).T
```
{% endcapture %}
{% include ft-chart.html id="jlb-dates" src="/assets/data/article-charts.json" label="Return a year of Japanese shares with dividends and a ten-year Japanese government bond, from the end of 1989 to each year from 1992 to 2025, and from each year from 1989 to 2015 to December 2025" code=code_dates mcp="Using Kenneth French's market return of Japan in yen with dividends, what was the compound return a year from January 1990 to December 2012 and from January 1990 to December 2025, and from January 1991 to December 2025?" %}

**Counted to the end of 2012, the buyer of 1989 had lost about 3% a year in shares and earned about 4% a year in the bond.**

At that point 100 yen in shares was worth about 47 yen and 100 yen in the bond about 262 yen. Any study of Japan that stopped before Abenomics would have found a long run in which shares lost to bonds by a wide margin, and one that stopped a few months before the end of 2025 would still have found bonds ahead. With a result that moves this much when the end date shifts by a few months, I would not read the close finish with the ten-year bond in 2025 as a lasting answer either.

The start date matters just as much. Bought a year later, at the end of 1990 after the first big fall, shares earned 4.1% a year to 2025, against 2.6% for the bond. Bought at the end of 1992 the gap was larger still, 5.2% against 2.0%, and from almost every later year in the second tab shares were clearly ahead. So the poor result after 36 years is what the buyer at the very top got. Anyone who bought later did better in shares than in the ten-year bond.

## What This Means for a Long-Run Return Assumption

From this start the textbook claim did not hold. After 36 years Japanese shares had earned no more than government bonds, and for more than two decades they were far behind. From every later year-end start in the test, though, shares did beat the ten-year bond by 2025, which is what the claim says should happen over long periods on average.

I take two points from this for anyone who sets return assumptions. An assumption such as "shares beat bonds over 20 years" describes the average start across many markets, and a start at a very high valuation can sit far below that average for decades. A plan that begins at such a price should be tested on a path like Japan's, with the low point in year 13 and the catch-up only in years 23 to 36. Next to that, the risk in this test came from one market and one purchase. A saver who kept buying every month did far better, and an investor who spread the money over [other markets as well as Japan](/articles/home-bias-equity-returns) would have had a very different 36 years. My reading is that Japan after 1989 shows what happens when everything rides on a single market bought at a single, very high price, and it says much less about shares as such.

[^fp]: [Kenneth R. French and James M. Poterba, Were Japanese Stock Prices Too High?, Journal of Financial Economics (1991)](https://ideas.repec.org/a/eee/jfinec/v29y1991i2p337-363.html){:target="_blank"}

### Data and method

**Source:** the daily closes of the Nikkei 225 via FinancialModelingPrep; Kenneth French's value-weighted market return of Japan in yen, with dividends, from his international country files (MSCI data to 2006, Bloomberg from 2007); the OECD's share price index of Japan and its ten-year government bond yield; the yearly Japanese government bond returns of the Jordà-Schularick-Taylor Macrohistory Database (R6), to 2020; Japan's consumer price index from the OECD to 2021 and the Statistics Bureau of Japan from 2015. All from December 1989 to 31 December 2025.

**How the series is built:** the broad market with dividends is a monthly total return index in yen. The OECD share price index is a monthly average of daily closes without dividends. The bond is a ten-year government bond bought at par at the month's yield, held for one month and sold at the next month's yield with 119 months left, with no costs or taxes. It stands for a Japanese bond fund of constant maturity, not for any bond that was traded.

**What I did to it:** every series starts at the end of December 1989 = 100 (the Nikkei at its record close of 29 December). Real values divide by the consumer price index, which chains the OECD series to the Statistics Bureau series on their overlap from 2015 to 2021. A yield of exactly zero, in two months of 2020, uses the limit of the bond price formula. The saver puts 10,000 yen in at the start of every month from January 1990 to December 2025, 432 payments; the return a year on that money is the rate that turns those payments into the final value.

**Limits:** one market from one starting price. The ten-year bond built from yields is a model, and the yearly Japanese bond returns of the Jordà-Schularick-Taylor Macrohistory Database (R6), which end in 2020, are higher; the article shows both. The comparison leaves out costs, taxes and currency: a foreign investor who held Japanese shares in dollars got a different path, because the yen rose strongly against the dollar in the 1990s and 2000s.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the prices ([historical data docs](/projects/financetoolkit/docs/toolkit)), the OECD series ([economics docs](/projects/financetoolkit/docs/economics)) and Kenneth French's data ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns its data.

**Further reading:** Kenneth French and James Poterba's paper, linked above, on how much of Japan's high price-earnings ratio in the late 1980s came from accounting; Aizhan Anarkulova, Scott Cederburg and Michael O'Doherty, [Stocks for the Long Run? Evidence from a Broad Sample of Developed Markets](https://doi.org/10.1016/j.jfineco.2021.06.040){:target="_blank"} (Journal of Financial Economics, 2022), on how often stock markets lost money over long periods; and, on this site, [whether shares get safer over longer horizons](/articles/time-diversification), across 16 markets since 1871.

{% include ft-charts-script.html %}
