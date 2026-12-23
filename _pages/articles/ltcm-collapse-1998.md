---
title: "LTCM Collapse 1998: How 25 to 1 Leverage Forced a Rescue"
seo_title: "Long-Term Capital Management Collapse: What Happened in 1998"
date: 2032-08-31 15:00:00 +0200
last_modified_at: 2030-07-02
permalink: /articles/ltcm-collapse-1998
excerpt: "In 1998 one of the most admired hedge funds in the world had borrowed so much that a few bad weeks nearly brought it down, and its lenders were called to the New York Fed to decide what to do."
description: "Long-Term Capital Management's collapse in 1998: leverage above 25 to 1, a $3.6 billion rescue by 14 firms, a 19.3% S&P 500 fall and three Fed rate cuts."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "In the summer of 1998 a fund run by famous traders and two Nobel laureates ran into markets it had not planned for. Why did its trouble become a problem for everyone else?"
cover:
  image: /assets/images/articles/ltcm-collapse-1998/cover.jpg
  alt: "The corner of a tall building of rough sandstone and limestone blocks with rows of arched and square windows, seen from the street below, with street lamps and an American flag in front of it."
  credit: "The Federal Reserve Bank of New York at 33 Liberty Street, where the recapitalisation was agreed, April 2013, Beyond My Ken, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:2013_Federal_Reserve_Bank_of_New_York_from_west.jpg"
  position: "50% 50%"
  creator: "Beyond My Ken"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the summer of 1998 the American economy was in its eighth year of growth, and the crisis that had run through Thailand, Indonesia and South Korea the year before seemed to have passed Wall Street by. In Greenwich, Connecticut, a hedge fund called Long-Term Capital Management (LTCM) was one of the most admired names in finance. It was started in 1994 by John Meriwether, who had run the bond arbitrage desk at Salomon Brothers, and among its partners were Myron Scholes and Robert Merton, who received the Nobel prize in economics in 1997 for their work on pricing options.

In 1995 and 1996 the fund earned its investors more than 40% a year, and at the end of 1997 it even handed part of the money back to its outside investors.[^mcd] In 1998 it took only a few weeks to bring that fund close to failure, and the Federal Reserve came to see that as everyone's problem.

## A Default in Moscow Shook Markets Far Away

On 17 August 1998 Russia devalued the rouble and stopped paying on its domestic government debt. Investors who lost money there, many of them on borrowed money, had to raise cash and sold whatever they could sell elsewhere, much as they had done [after Mexico's devaluation of December 1994](/articles/tequila-crisis-1994). Within weeks the S&P 500, the index of large American companies, was falling fast, and investors braced for more:

{% capture code_sp500 %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC", "^VIX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-07-01", end_date="1998-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)

sp500 = close["^GSPC"]
record = sp500.loc[:"1998-07-31"].max()
low = sp500.loc["1998-07-17":].min()
fall = low / record - 1

# the first close at or above the record of 17 July
after = sp500.loc["1998-07-20":]
back = after[after >= record].index[0]

economics = Economics(start_date="1998-07-01", end_date="1998-12-31")

# roubles per dollar
rouble = economics.get_exchange_rates(countries=["Russia"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="ltcm-sp500" src="/assets/data/article-charts.json" label="Daily closing level of the S&P 500, expected swings (VIX) and roubles per dollar, 1 July to 31 December 1998" code=code_sp500 mcp="What were the daily closes of the S&P 500 (^GSPC) and the VIX (^VIX) from 1 July to 31 December 1998, what was the rouble rate per dollar on each of those days according to the BIS, on which days were the highest and lowest close of the S&P 500, and on which day did it first close above its high of 17 July again?" %}

**Within six weeks of its record in July the S&P 500 had lost almost a fifth of its value.**

Russia's economy was small next to the American one, and share prices had started to slip before the default. What spread was the selling. A fund that lost on Russian bonds had to give its lenders more collateral, meaning assets pledged against its loans. To raise it, the fund sold whatever found a buyer, such as Brazilian bonds, mortgage securities or shares, and that pushed down prices in markets that had nothing to do with Russia.

The VIX measures how much investors expect the index to swing over the next month, based on what they pay for options that protect them. By the end of August it had nearly tripled, and it stayed high into October.

## The Fund Bet That Small Gaps Would Close

LTCM did not bet on whether share prices or interest rates would rise or fall. Most of its positions came in pairs. It bought a bond that looked cheap, usually one that was harder to trade or carried some risk of default, and sold a similar bond that looked expensive, usually a government bond that everyone wanted. It made money when the gap between the two narrowed. In 1998 the gaps between corporate and government bonds, and between old and new government bonds, moved the wrong way:

{% capture code_spreads %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixed_income = FixedIncome(start_date="1997-01-01", end_date="1999-12-31")

# the par yields the Treasury publishes each day
treasury = fixed_income.get_treasury_rates()
treasury.index = treasury.index.astype(str)

# Moody's Baa yield minus the 10-year Treasury yield
spread = fixed_income.get_moodys_corporate_bond_yields(spread=True)
spread.index = spread.index.astype(str)
spread = spread.loc["1998-07-01":"1998-12-31", ["Baa"]]
widening = spread.loc["1998-10-16"] - spread.loc["1998-07-17"]

# the 20-year yield (older bonds) minus the 30-year yield (the newest bond), in basis points
old_minus_new = (treasury["20 Year"] - treasury["30 Year"]) * 10000
before = old_minus_new.loc["1997-01-01":"1998-07-31"].mean()

# the Baa spread up to December 2025, as a monthly average of the daily values
long_run = FixedIncome(start_date="1997-01-01", end_date="2025-12-31")
baa = long_run.get_moodys_corporate_bond_yields(spread=True)["Baa"].dropna()
baa.index = baa.index.astype(str)
baa_monthly = baa.groupby(baa.index.str[:7]).mean()
december_2025 = baa_monthly.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="ltcm-spreads" src="/assets/data/article-charts.json" label="Extra yield of Moody's Baa corporate bonds over the 10-year Treasury yield, daily in 1998 and monthly from 1997 to 2025, and the gap between the 20-year and 30-year Treasury yields, 1997 to 1999" code=code_spreads mcp="What was the extra yield of Moody's Baa corporate bond yield over the 10-year Treasury yield on each day from 1 July to 31 December 1998, how did the gap between the 20-year and the 30-year Treasury yield change between 17 July and 16 October 1998, and what was the monthly average of that extra yield from January 1997 to December 2025?" %}

**When investors fled to the safest government bonds, the gaps the fund had bet on grew wider instead of smaller.**

Baa is the lowest grade of corporate bond that still counts as investment grade. Between July and October the extra yield on these bonds over a 10-year Treasury bond widened by about a full percentage point. Corporate bond yields hardly changed. Treasury yields fell sharply, because investors wanted the safest paper they could find. For a fund that owned the corporate bond and had sold the Treasury bond short against it, every rise in the Treasury bond's price, which is what a falling yield means, was a loss.

Inside the Treasury market the newest 30-year bond was the one everyone traded, and older bonds usually paid a little more. Buying the older bond and selling the newest one was among the fund's best-known trades. By the middle of October the older bonds paid about four times their usual extra yield.

This extra yield widened again in later crises, most of all late in 2008 during the financial crisis and again for a few weeks in March 2020. In December 2025 it averaged about 1.75 percentage points, close to the 1.7 it stood at in July 1998.

## Borrowed Money Left No Room for Error

Each of these gaps was small, so the fund borrowed heavily to make them worth betting on. By the end of August it held more than 25 dollars of bonds, shares and other assets for every dollar of the capital it had started the year with.[^pwg] At that ratio a loss of 4% on the assets is enough to wipe out the capital. And most of its trades went wrong at the same time.

**In August alone the fund lost almost half of the capital it had left.**

That loss raised the leverage, the ratio of assets to capital, without the fund doing anything, because the assets were still there and much of the capital was not. The banks that lent to the fund and traded with it asked for more collateral, and every sale it made to meet them pushed the prices of its own positions further against it. Early in September the partners wrote to their investors that the fund had lost more than half of its value that year and that they were looking for new capital.[^mcd]

## Days the Risk Models Had Called Almost Impossible

The fund's risk models were built on how much its positions had moved in the past. Volatility is the size of an ordinary daily move, measured here over the year before each day. A day that scores 3 saw a move three times as large as an ordinary one. Measured that way, the S&P 500 and the yen had some extraordinary days between July and October 1998:

{% capture code_sigma %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="1998-12-31", benchmark_ticker=None)

# each daily change divided by the volatility of the 252 changes before it
sp500_moves = toolkit.econometrics.get_move_significance()
sp500_moves.index = sp500_moves.index.astype(str)
sp500_sigma = sp500_moves["Volatility Multiple"].loc["1998-07-01":"1998-10-30"]

economics = Economics(start_date="1990-01-01", end_date="1998-12-31")

# yen per dollar
yen = economics.get_exchange_rates(countries=["Japan"], period="daily")

econometrics = Econometrics(data=yen.dropna())

yen_moves = econometrics.get_move_significance()
yen_moves.index = yen_moves.index.astype(str)
yen_sigma = yen_moves["Volatility Multiple"].loc["1998-07-01":"1998-10-30"]
```
{% endcapture %}
{% include ft-chart.html id="ltcm-sigma" src="/assets/data/article-charts.json" label="Each day's change in the S&P 500 and the yen per dollar, in units of a typical day's move, 1 July to 30 October 1998" code=code_sigma mcp="How large were the daily moves of the S&P 500 (^GSPC) and of the yen per dollar between 1 July and 30 October 1998, each divided by the standard deviation of the 252 daily changes before it, with data from 1990, and which was the largest one-day fall of the S&P 500 since 1990?" %}

**On the worst day for shares, the last day of August, the fall was almost six times as large as an ordinary move in the year before.**

One such day can be bad luck. In these weeks they came in a cluster, falls and rises alike. In the calm years before, such days had been rare, so a model fed with those years put almost no weight on a stretch like this one.

The large days also came in several markets at once, even though the fund had counted on its positions moving independently. Early in October the dollar lost more than a tenth of its value against the yen in two days, the largest falls against the yen in the data since 1990, and Treasury yields jumped back up within the same week. My reading is that investors who had borrowed cheaply in yen to buy higher-yielding assets elsewhere were all getting out together. That fits the timing, but prices can't prove who was selling.

## Fourteen Firms Met at the New York Fed

By the middle of September LTCM could no longer meet its lenders' demands, and those lenders were also the other party to thousands of its contracts. The New York Fed feared that in a default each of them would rush to close out its contracts and sell the collateral at once, in markets that already had too few buyers, and called the largest creditors together.[^mcd] On the morning of 23 September an outside investor group's offer to buy the fund lapsed, and later that day 14 banks and securities firms agreed to put in new capital in return for 90% of it.[^pwg]

Alan Greenspan, the chairman of the Federal Reserve, told Congress a week later that if the failure had made markets seize up, "substantial damage could have been inflicted on many market participants, including some not directly involved with the firm".[^greenspan] In the weeks that followed, the Fed lowered its main interest rate, the federal funds target, and shares in three of those creditors fell for another two weeks before they recovered:

{% capture code_rescue %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1998-07-01", end_date="1998-12-31")

rates = economics.get_central_bank_policy_rate(period="daily")
rates.index = rates.index.astype(str)
target = rates["United States"].ffill()
changes = target[target.diff() != 0]

# Citigroup (Travelers until 8 October 1998), Chase Manhattan and Morgan Stanley Dean Witter
toolkit = Toolkit(["C", "JPM", "MS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-07-01", end_date="1998-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)

indexed = close / close.loc["1998-07-17"] * 100
lows = indexed.loc["1998-07-17":].min() / 100 - 1
year_end = indexed.loc["1998-12-31"] / 100 - 1
```
{% endcapture %}
{% include ft-chart.html id="ltcm-rescue" src="/assets/data/article-charts.json" label="Federal funds target rate, daily, 1 July to 31 December 1998, and daily share prices of Citigroup, Chase Manhattan and Morgan Stanley Dean Witter, 17 July 1998 = 100" code=code_rescue mcp="What was the central bank policy rate of the United States on each day from 1 July to 31 December 1998 according to the BIS, and on which days did it change? Also, what were the daily closing prices of Citigroup (C), JPMorgan Chase (JPM) and Morgan Stanley (MS) over the same period, indexed to 100 on 17 July 1998?" %}

**The Federal Reserve cut its interest rate three times in two months, once between its scheduled meetings.**

The rescue did not end the selling straight away. Two weeks later share prices were back near their August low, and shares in two of the three banks were worth less than half their July price. Investors could not see how much each bank had lent to funds like LTCM, so they marked all of them down.

The turn came with the second cut in the middle of October, and by late November the S&P 500 was back at a record. Whether the rescue or the cheaper money did that can't be read from the data, because they came within three weeks of each other.

No public money went into the fund.[^mcd] The 14 firms paid with their own money, and the loss stayed with the partners and the earlier investors, who were left with a tenth of the fund. Even so, Greenspan granted in the same testimony that "the issue of moral hazard arises" whenever public involvement softens private losses.[^greenspan] When a central bank helps arrange the way out, lenders may expect the same for the next large borrower and demand less of it.

## Then and Now: Archegos Failed and Nobody Stepped In

In March 2021 another lightly supervised investor that relied on borrowed money failed. Archegos Capital Management was the family office of Bill Hwang, which invested his own fortune. Through contracts with several banks, it had bets on a handful of companies worth several times its own capital.[^sec] When those shares fell it could not meet the banks' margin calls, their demands for more collateral, and the banks sold. The shares Archegos held and the banks that had lent to it felt the blow that spring:

{% capture code_archegos %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# ViacomCBS, Discovery, Credit Suisse, Nomura
toolkit = Toolkit(["VIAC", "DISCA", "CS", "NMR", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2021-04-30", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)

indexed = close.loc["2021-02-01":] / close.loc["2021-03-22"] * 100
four_sessions = close.loc["2021-03-26"] / close.loc["2021-03-22"] - 1
to_end_of_april = close.loc["2021-04-30"] / close.loc["2021-03-22"] - 1

# each daily change divided by the volatility of the 252 changes before it
moves = toolkit.econometrics.get_move_significance()
moves.index = moves.index.astype(str)
sigma = moves["Volatility Multiple"].loc["2021-03-22":"2021-04-30"]
```
{% endcapture %}
{% include ft-chart.html id="ltcm-archegos" src="/assets/data/article-charts.json" label="Daily share prices of ViacomCBS, Discovery, Credit Suisse and Nomura, and the S&P 500, 1 February to 30 April 2021, 22 March 2021 = 100" code=code_archegos mcp="What were the daily closing prices of ViacomCBS (VIAC), Discovery (DISCA), Credit Suisse (CS), Nomura (NMR) and the S&P 500 (^GSPC) from 22 March to 30 April 2021, and how much did each change between 22 and 26 March and between 22 March and 30 April?" %}

**Within a week two of the shares Archegos held lost roughly half their value, while the S&P 500 closed at a record.**

Credit Suisse, one of its lenders, lost about $5.5 billion on it.[^cs] The wider market barely noticed, and there was no meeting at the New York Fed and no rate cut.

The leverage and the blind spot were the same as in 1998: each lender knew its own part and nobody knew the whole. The difference was in where the positions sat. Archegos owned a few shares, so its selling hit those shares and the banks that financed them. LTCM was in government bonds, swaps, mortgages and options in many countries, markets that other investors on borrowed money relied on too. My reading is that this is why one failure was followed by a rescue by 14 firms and three rate cuts and the other by neither, although two cases can't prove it.

To spot a repeat of 1998, I would watch for unusually large days in several markets within a few weeks, and for widening gaps between assets that should trade alike, such as old and new government bonds. Those gaps widen when investors on borrowed money are forced out. No price series shows the leverage itself. In both episodes it sat in contracts with the banks, and its full size was known only after the fund had failed.

[^mcd]: [William McDonough, statement before the House Committee on Banking and Financial Services, 1 October 1998](https://www.newyorkfed.org/newsevents/speeches/1998/mcd981001){:target="_blank"}
[^greenspan]: [Alan Greenspan, testimony on private-sector refinancing of LTCM, 1 October 1998](https://www.federalreserve.gov/boarddocs/testimony/1998/19981001.htm){:target="_blank"}
[^pwg]: [President's Working Group on Financial Markets, Hedge Funds, Leverage, and the Lessons of Long-Term Capital Management, April 1999](https://home.treasury.gov/system/files/236/hedgfund.pdf){:target="_blank"}
[^sec]: [Securities and Exchange Commission, charges against Archegos and its founder, 27 April 2022](https://www.sec.gov/news/press-release/2022-70){:target="_blank"}
[^cs]: [Credit Suisse, second quarter 2021 report on Archegos](https://www.sec.gov/Archives/edgar/data/1159510/000137036821000064/a210729-ex992.htm){:target="_blank"}

### Data and method

**Source:** daily closing levels of the S&P 500 and the VIX and daily closing prices of the shares, through FinancialModelingPrep; the [daily par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} of the U.S. Department of the Treasury; [Moody's seasoned Baa corporate bond yield](https://fred.stlouisfed.org/series/BAA10Y){:target="_blank"} relative to the 10-year Treasury yield, from FRED, for 1998 and up to December 2025 for the last tab of the second chart; and the [exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} and [policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements. LTCM's capital, assets, losses and the terms of its recapitalisation are from the report of the President's Working Group listed below. The balance sheet of more than $125 billion is that of 31 August 1998, and the leverage of more than 25 to 1 sets it against the capital of 1 January, as the report does.

**How the series is built:** the indices are price indices without dividends, and share prices are adjusted for splits. The Treasury's yields are par yields read from a curve fitted through quotes at about 3.30 in the afternoon. Moody's yields are averages over seasoned bonds with long maturities. The BIS records a policy rate on the day a change took effect.

**What I did to it:** I measured falls from the record close of 17 July 1998 and counted sessions from that day. The move in units of volatility is each daily change divided by the standard deviation of the 252 daily changes before it, with data from January 1990 so that every day of 1998 has a full year behind it. The Baa spread from 1997 to 2025 is the average of the daily values in each month. The gap between old and new Treasury bonds is the 20-year minus the 30-year par yield. The Treasury's [description of its curve](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology){:target="_blank"} says that until 2020 the 20-year range came from composites of off-the-run bonds. Bank and Archegos share prices are set to 100 on 17 July 1998 and 22 March 2021.

**Limits:** none of these series is one of LTCM's actual positions, which were never published in detail. The Baa spread compares bonds of different maturities and the 20-year minus 30-year gap also contains the slope of the curve, so both are proxies for the trades described. The three bank share prices belong to companies that have since merged and changed names. Closing data misses the moves within a day.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these sources directly ([Fixed Income docs](/projects/financetoolkit/docs/fixedincome), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** President's Working Group on Financial Markets, "[Hedge Funds, Leverage, and the Lessons of Long-Term Capital Management](https://home.treasury.gov/system/files/236/hedgfund.pdf){:target="_blank"}" (April 1999), the official account with the fund's balance sheet. Franklin Edwards, "[Hedge Funds and the Collapse of Long-Term Capital Management](https://www.aeaweb.org/articles?id=10.1257/jep.13.2.189){:target="_blank"}" (Journal of Economic Perspectives, volume 13, number 2, 1999, pages 189 to 210). Philippe Jorion, "[Risk Management Lessons from Long-Term Capital Management](https://ideas.repec.org/a/bla/eufman/v6y2000i3p277-300.html){:target="_blank"}" (European Financial Management, volume 6, number 3, 2000, pages 277 to 300).

{% include ft-charts-script.html %}
