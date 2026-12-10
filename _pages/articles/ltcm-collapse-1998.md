---
title: "LTCM Collapse 1998: How 25 to 1 Leverage Forced a Rescue"
seo_title: "Long-Term Capital Management Collapse: What Happened in 1998"
date: 2028-09-26 15:00:00 +0200
last_modified_at: 2028-09-26
permalink: /articles/ltcm-collapse-1998
excerpt: "Long-Term Capital Management started 1998 with $4.8 billion of capital and held more than $125 billion of assets. On 23 September, 14 firms put in $3.6 billion to keep it from failing, after six weeks in which the S&P 500 lost 19.3% and corporate bond spreads widened by more than a percentage point."
description: "Long-Term Capital Management's collapse in 1998: leverage above 25 to 1, a $3.6 billion rescue by 14 firms, a 19.3% S&P 500 fall and three Fed rate cuts."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "A hedge fund with two Nobel laureates among its partners borrowed more than 25 dollars for every dollar of its own. What did the markets of August and September 1998 do that its models had not allowed for?"
key_points:
  - "Long-Term Capital Management held more than $125 billion of assets against the $4.8 billion of capital it started 1998 with, so a loss of 4% on its assets was enough to wipe it out."
  - "Between 17 July and 16 October 1998 the spread of Baa corporate bonds over Treasuries widened from 1.68 to 2.77 percentage points, and on 31 August the S&P 500 fell 6.8%, which was 5.9 times its normal daily move."
  - "The damage to markets did not last: after a $3.6 billion recapitalisation by 14 firms and three rate cuts by the Federal Reserve, the S&P 500 was back at a record on 23 November 1998."
cover:
  image: /assets/images/articles/ltcm-collapse-1998/cover.jpg
  alt: "The corner of a tall building of rough sandstone and limestone blocks with rows of arched and square windows, seen from the street below, with street lamps and an American flag in front of it."
  credit: "The Federal Reserve Bank of New York at 33 Liberty Street, where the recapitalisation was agreed, April 2013, Beyond My Ken, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:2013_Federal_Reserve_Bank_of_New_York_from_west.jpg"
  position: "50% 50%"
  creator: "Beyond My Ken"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 23 September 1998, 14 banks and securities firms agreed at the Federal Reserve Bank of New York to put $3.6 billion into a hedge fund from Greenwich, Connecticut, in return for 90% of it. The fund, Long-Term Capital Management (LTCM), had started that year with $4.8 billion of capital, and at the end of August it held more than $125 billion of assets.

How could a fund lose nearly all of its capital in a few weeks without a single large bet going wrong? With more than 25 dollars of assets for every dollar of capital, a loss of 4% on the assets is enough, and in August and September 1998 the many small price gaps the fund expected to close all widened together. The spread of Baa corporate bonds over Treasuries went from 1.68 to 2.77 percentage points and the S&P 500 lost 19.3% in six weeks. This matters beyond one fund, because leverage turns a modest fall in prices into forced selling, and forced selling by a large holder moves the prices again. I follow the episode with daily share prices, Treasury yields, corporate bond spreads and exchange rates from July to December 1998, and take the fund's own figures from the report that the President's Working Group on Financial Markets published in April 1999.

## The S&P 500 Lost 19.3% in Six Weeks

The trigger was far from Greenwich. On 17 August 1998 Russia devalued the rouble and stopped paying on its domestic government debt. Investors who lost money there, many of them leveraged as well, sold what they could sell elsewhere, much as they had [after Mexico's devaluation of December 1994](/articles/tequila-crisis-1994). The S&P 500 in the second half of 1998, with the VIX and the rouble in the other tabs:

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
{% include ft-chart.html id="ltcm-sp500" src="/assets/data/article-charts.json" label="S&P 500 and VIX, daily closing levels, and roubles per dollar, 1 July to 31 December 1998" code=code_sp500 mcp="What were the daily closes of the S&P 500 (^GSPC) and the VIX (^VIX) from 1 July to 31 December 1998, on which days were the highest and lowest close of the S&P 500, and on which day did it first close above its high of 17 July again?" %}

**From its record close of 1,186.75 on 17 July the S&P 500 fell to 957.28 on 31 August, a loss of 19.3% in 31 sessions.** That is just short of the 20% that defines a bear market. A dollar cost 6.29 roubles on 14 August and 20.8 on 8 September.

Russia alone does not explain it. The index was already 10.4% below its record on 14 August, the last close before the devaluation, and Russia's economy was small next to the losses that followed in American shares. It was the selling that spread. A fund that loses on Russian bonds and has to meet its lenders' demands for more collateral sells its Brazilian bonds, its mortgage securities or its shares, whichever it can find a buyer for.

Option prices show how far that went. The VIX, the volatility of the S&P 500 over the next 30 days that option prices imply, closed at 16.23 on 17 July and at 44.28 on 31 August. It peaked at 45.74 on 8 October, its highest close in the nine years of data to the end of 1998.

## Corporate Spreads Widened by 1.1 Percentage Points

LTCM did not bet on the direction of share prices or interest rates. Most of its positions were pairs. It bought a bond that looked cheap, usually one that was harder to trade or carried some credit risk, and sold a similar bond that looked expensive, usually a government bond that everyone wanted. The profit came when the gap between the two narrowed, and because each gap was small the fund borrowed heavily to make it worth having. Treasury yields, the corporate spread and the gap between old and new Treasury bonds in 1998:

{% capture code_spreads %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixed_income = FixedIncome(start_date="1997-01-01", end_date="1999-12-31")

# the par yields the Treasury publishes each day
treasury = fixed_income.get_treasury_rates()
treasury.index = treasury.index.astype(str)
yields = treasury.loc["1998-07-01":"1998-12-31", ["2 Year", "10 Year", "30 Year"]]

# Moody's Aaa and Baa yields minus the 10-year Treasury yield
spread = fixed_income.get_moodys_corporate_bond_yields(spread=True)
spread.index = spread.index.astype(str)
spread = spread.loc["1998-07-01":"1998-12-31", ["Baa", "Aaa"]]
widening = spread.loc["1998-10-16"] - spread.loc["1998-07-17"]

# the 20-year yield (older bonds) minus the 30-year yield (the newest bond), in basis points
old_minus_new = (treasury["20 Year"] - treasury["30 Year"]) * 10000
before = old_minus_new.loc["1997-01-01":"1998-07-31"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ltcm-spreads" src="/assets/data/article-charts.json" label="US Treasury yields of 2, 10 and 30 years, the spread of Moody's Baa and Aaa corporate bond yields over the 10-year Treasury yield, daily, 1 July to 31 December 1998, and the 20-year minus the 30-year Treasury yield, 1997 to 1999" code=code_spreads mcp="What were the US Treasury par yields of 2, 10, 20 and 30 years on each day from 1 July to 31 December 1998, on which day was the 10-year yield lowest, and how did the gap between the 20-year and the 30-year yield change between 17 July and 16 October 1998?" %}

**The spread of Baa corporate bonds over the 10-year Treasury yield widened from 1.68 percentage points on 17 July to 2.77 on 16 October.** In the year and a half before, it had stayed between 1.40 and 1.74.

Almost none of that came from corporate bonds getting cheaper. The Baa yield itself was 7.19% on 17 July and 7.21% on 16 October. What moved was the Treasury side, where the 10-year yield fell from 5.51% to 4.16% on 5 October because investors wanted the safest and most tradable paper they could get. For a holder of corporate bonds without leverage that was a quiet three months. For a fund that owned the corporate bond and had sold the Treasury against it, the whole fall in the Treasury yield was a loss.

The same preference shows inside the Treasury market. The 30-year yield followed the bond the Treasury had sold last, which traded most easily, and the 20-year yield was read from older bonds. The older bonds yielded 8 basis points more on average from January 1997 to July 1998, and 34 basis points more on 16 October. Buying the old bond and selling the new one was one of the fund's best-known trades, and it rested on that gap going back to normal.

Leverage is what made this fatal. With $125 billion of assets on $4.8 billion of capital, each 1% lost on the assets costs 26% of the capital. In August alone the fund lost $1.8 billion, which is about 1.4% of that balance sheet and was 44% of the $4.1 billion of capital it had left at the end of July. The loss also raised the leverage by itself, because the assets were still there and the capital, at $2.3 billion, was not. Lenders then asked for more collateral, and meeting them meant selling into the same markets.

## A Fall of 5.9 Times Normal Volatility

The fund's risk models were built on how much its positions had moved in the past. One way to see what 1998 did to such a model is to divide each day's move by the volatility of the year before it, the standard deviation of the 252 daily changes that came earlier. A value of 3 then means a day three times as large as an ordinary one. The S&P 500 and the yen from July to October 1998, measured that way:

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
{% include ft-chart.html id="ltcm-sigma" src="/assets/data/article-charts.json" label="Daily change of the S&P 500 and of the yen per dollar divided by the volatility of the 252 daily changes before it, 1 July to 30 October 1998" code=code_sigma mcp="How unusual were the daily moves of the S&P 500 (^GSPC) between 3 August and 15 October 1998, measured in units of its trailing volatility of the year before with data from 1990, and which was the largest one-day fall since when?" %}

**On 31 August 1998 the S&P 500 fell 6.8%, which was 5.9 times its daily volatility of the year before.** It was the largest fall since 27 October 1997, when the Asian crisis reached Wall Street.

One such day can be bad luck. Between 3 August and 15 October the index had six days beyond three times its volatility, three falls and three rises, which is one session in nine. From 1991 to July 1998 it had been one session in 83, and a normal distribution allows one in about 370. A model fed with the calm years before 1998 therefore put almost no weight on a stretch like this one.

The other trouble was that the large days came in several markets, where the fund had counted on its positions being unrelated. On 7 October the dollar fell 7.0% against the yen, from 132.72 to 123.45, and on 8 October another 5.3%. Those were 6.8 and 4.7 times the yen's volatility and the two largest daily falls of the dollar against the yen in the data from 1990. The 10-year Treasury yield rose by 61 basis points in the four days from 5 to 9 October. My reading is that investors who had borrowed cheaply in yen to buy higher-yielding assets were all getting out together, which fits the timing, and the series can't prove who was selling.

## Three Rate Cuts and a Record in November

By the middle of September LTCM could no longer meet its lenders without help, and those lenders were also its trading partners in thousands of contracts. If the fund defaulted, each of them would have closed out its contracts and sold the collateral at once, in markets that were already thin. Alan Greenspan [told Congress on 1 October](https://www.federalreserve.gov/boarddocs/testimony/1998/19981001.htm){:target="_blank"} that if the failure had made markets seize up, 'substantial damage could have been inflicted on many market participants'. The New York Fed brought the creditors together and, in the words of its president William McDonough, ['not one penny of public money was spent or committed'](https://www.newyorkfed.org/newsevents/speeches/1998/mcd981001){:target="_blank"}. The federal funds target and the shares of three of those creditors:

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
toolkit = Toolkit(["C", "JPM", "MS", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-07-01", end_date="1998-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)

indexed = close / close.loc["1998-07-17"] * 100
lows = indexed.loc["1998-07-17":].min() / 100 - 1
year_end = indexed.loc["1998-12-31"] / 100 - 1
```
{% endcapture %}
{% include ft-chart.html id="ltcm-rescue" src="/assets/data/article-charts.json" label="Federal funds target rate, daily, 1 July to 31 December 1998, and share prices of Citigroup, Chase Manhattan and Morgan Stanley Dean Witter next to the S&P 500, 17 July 1998 = 100" code=code_rescue mcp="What was the central bank policy rate of the United States on each day from 1 July to 31 December 1998 according to the BIS, and on which days did it change?" %}

**The Federal Reserve lowered its target from 5.5% to 4.75% in three steps, on 29 September, 15 October and 17 November.** The second cut came between two scheduled meetings.

The recapitalisation did not end the selling. The S&P 500 fell to 959.44 on 8 October, two weeks after the agreement, and bank shares fell further than the index. At their low on 7 October Citigroup was 55.7% below its price of 17 July, Morgan Stanley Dean Witter 60.3% and Chase Manhattan 46.3%. Investors could not see how much each bank had lent to funds like LTCM, so they marked all of them down.

The turn came with the second cut. The index gained 4.2% on 15 October and closed at 1,188.21 on 23 November, above its record of July, 90 sessions after it was set. Whether the rescue or the cheaper money did that can't be read from the data, because they came within three weeks of each other. The banks took longer. Chase ended the year 5.3% below its July price and Citigroup 30.7%.

The loss stayed with the fund's partners and its earlier investors, who were left with 10% of it. The 14 firms paid with their own money, which is the difference with a bailout. Greenspan granted in the same testimony that the issue of moral hazard arises whenever public involvement softens private losses. When a central bank arranges the way out, lenders may expect the same for the next large borrower and ask less of it.

## Then and Now: Archegos Cost Credit Suisse $5.5 Billion and the Index Rose

In March 2021 another lightly supervised investor with borrowed positions failed, and this time nobody stepped in. Archegos Capital Management, the family office of Bill Hwang, had [more than $36 billion of capital and $160 billion of exposure](https://www.sec.gov/news/press-release/2022-70){:target="_blank"} on 22 March, according to the Securities and Exchange Commission. It held that exposure in a handful of companies through swaps with several banks. When the shares fell it told its banks on 24 March that it could not meet the next margin calls, and the banks sold. Three of its holdings, with two of its lenders and the S&P 500 in the second tab:

{% capture code_archegos %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# ViacomCBS, Discovery, GSX Techedu (later Gaotu Techedu), Credit Suisse, Nomura
toolkit = Toolkit(["VIAC", "DISCA", "GOTU", "CS", "NMR", "^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2021-04-30", benchmark_ticker=None)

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
{% include ft-chart.html id="ltcm-archegos" src="/assets/data/article-charts.json" label="Share prices of ViacomCBS, Discovery, GSX Techedu, Credit Suisse and Nomura and the S&P 500, daily, 1 February to 30 April 2021, 22 March 2021 = 100" code=code_archegos mcp="What were the daily closing prices of ViacomCBS (VIAC), Discovery (DISCA), Credit Suisse (CS), Nomura (NMR) and the S&P 500 (^GSPC) from 22 March to 30 April 2021, and how much did each change between 22 and 26 March and between 22 March and 30 April?" %}

**ViacomCBS lost 51.9% in the four sessions from 22 to 26 March 2021, while the S&P 500 gained 0.9% and closed at a record.** On 26 March alone ViacomCBS and Discovery each fell 27%, which was 6.6 and 8.3 times their daily volatility.

Credit Suisse alone [lost about $5.5 billion](https://www.sec.gov/Archives/edgar/data/1159510/000137036821000064/a210729-ex992.htm){:target="_blank"}, and by 30 April its shares were 19.6% below their price of 22 March. The index never moved by more than 1.2 times its volatility on any day of those six weeks. There was no meeting at the New York Fed and no rate cut.

The leverage and the blind spot were the same as in 1998. Each lender saw its own part of the exposure. Where the positions sat was different. Archegos owned a few shares, so its selling hit those shares and the banks that financed them. LTCM was in government bonds, swaps, mortgages and share options in many countries, in markets that other leveraged investors relied on for their own funding. My reading is that this is why one failure took 14 firms and three rate cuts and the other needed none, and two cases can't prove it.

What I would watch for the 1998 kind is the gaps between assets that should trade alike, such as old and new government bonds or swaps and the bonds under them, because they widen when leveraged holders are being forced out. Days of three times volatility that arrive in several markets within weeks are a second sign. The leverage itself is the part no price series shows. In both episodes it sat in derivatives and was known in full only after the fund had failed.

### Data and method

**Source:** daily closing levels of the S&P 500 and the VIX and daily closing prices of the shares, through FinancialModelingPrep; the [daily par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} of the U.S. Department of the Treasury; [Moody's seasoned Aaa and Baa corporate bond yields](https://fred.stlouisfed.org/series/BAA10Y){:target="_blank"} relative to the 10-year Treasury yield, from FRED; and the [exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} and [policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements. LTCM's capital, assets, losses and the terms of its recapitalisation are from the report of the President's Working Group listed below. The balance sheet of more than $125 billion is that of 31 August 1998, and the leverage of more than 25 to 1 sets it against the capital of 1 January, as the report does.

**How the series is built:** the indices are price indices without dividends, and share prices are adjusted for splits. The Treasury's yields are par yields read from a curve fitted through quotes at about 3.30 in the afternoon. Moody's yields are averages over seasoned bonds with long maturities. The BIS records a policy rate on the day a change took effect.

**What I did to it:** I measured falls from the record close of 17 July 1998 and counted sessions from that day. The move in units of volatility is each daily change divided by the standard deviation of the 252 daily changes before it, with data from January 1990 so that every day of 1998 has a full year behind it. The gap between old and new Treasury bonds is the 20-year minus the 30-year par yield. The Treasury's [description of its curve](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology){:target="_blank"} says that until 2020 the 20-year range came from composites of off-the-run bonds. Bank and Archegos share prices are set to 100 on 17 July 1998 and 22 March 2021.

**Limits:** none of these series is one of LTCM's actual positions, which were never published in detail. The Baa spread compares bonds of different maturities and the 20-year minus 30-year gap also contains the slope of the curve, so both are proxies for the trades described. The three bank share prices belong to companies that have since merged and changed names. Closing data misses the moves within a day.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these sources directly ([Fixed Income docs](/projects/financetoolkit/docs/fixedincome), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** President's Working Group on Financial Markets, "[Hedge Funds, Leverage, and the Lessons of Long-Term Capital Management](https://home.treasury.gov/system/files/236/hedgfund.pdf){:target="_blank"}" (April 1999), the official account with the fund's balance sheet. Franklin Edwards, "[Hedge Funds and the Collapse of Long-Term Capital Management](https://www.aeaweb.org/articles?id=10.1257/jep.13.2.189){:target="_blank"}" (Journal of Economic Perspectives, volume 13, number 2, 1999, pages 189 to 210). Philippe Jorion, "[Risk Management Lessons from Long-Term Capital Management](https://ideas.repec.org/a/bla/eufman/v6y2000i3p277-300.html){:target="_blank"}" (European Financial Management, volume 6, number 3, 2000, pages 277 to 300).

{% include ft-charts-script.html %}
