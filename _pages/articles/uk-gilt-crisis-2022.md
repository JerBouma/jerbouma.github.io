---
title: "UK Gilt Crisis 2022: The Largest Yield Moves Since 1985"
seo_title: "UK Gilt Crisis 2022 Explained: Mini-Budget and Pension Funds"
date: 2028-05-23 15:00:00 +0200
last_modified_at: 2028-05-23
permalink: /articles/uk-gilt-crisis-2022
excerpt: "On 28 September 2022 the 20-year gilt yield fell 0.85 percentage points in a day, the largest daily move since 1985, after rising 1.17 points in four trading days. Tax cuts of £45 billion set it off, and pension funds that had borrowed to buy gilts made it that large."
description: "The UK gilt crisis of 2022 explained: the 20-year yield rose 1.17 points in four days after the mini-budget and fell 0.85 points when the Bank of England stepped in."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For a few weeks in 2022 a budget of tax cuts moved British government bonds further than any event in four decades. Much of that came from pension funds that had borrowed to buy them."
key_points:
  - "The 20-year gilt yield rose 1.17 percentage points in the four trading days to 27 September 2022, against 0.83 points in the largest four-day rise before it since 1985, in September 1992."
  - "On 28 September 2022, the day the Bank of England started buying gilts, the yield fell 0.85 points, 11.2 times its usual daily move and the largest daily change since 1985."
  - "The Bank bought £19.3 billion of gilts and most of the tax cuts were withdrawn on 17 October 2022. In May 2025 the yield stood at 5.57%, above its 2022 high of 5.04%, without a single daily move of 0.25 points on the way."
cover:
  image: /assets/images/articles/uk-gilt-crisis-2022/cover.jpg
  alt: "A large white stone government building with corner towers and rows of columns on a street corner in London, with traffic lights, a red bus and pedestrians in front of it."
  credit: "Government Offices Great George Street in London, the building of HM Treasury, October 2011, photo by Carlos Delgado, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Government_Offices_Great_George_Street.jpg"
  position: "50% 45%"
  creator: "Carlos Delgado"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On Wednesday 28 September 2022 the yield on 20-year British government bonds fell 0.85 percentage points, to 4.02% from 4.87%. In the Bank of England's daily record, which starts in 1985, no earlier day had seen a move of more than 0.49 points in either direction.

How does the government bond market of a rich country get to a day like that? Five days earlier the chancellor had announced tax cuts of £45 billion a year without a forecast to go with them, and the yield rose 1.17 points in four trading days. The tax cuts started the rise, and it became that large because pension funds had hedged their liabilities with borrowed money and had to sell gilts, as British government bonds are called, to meet their collateral calls. A government bond is a safe asset for a holder who can wait, and far less so for one who has borrowed against it. I follow the episode with the Bank of England's yield curves for conventional and index-linked gilts, the daily 10-year yields of the US Treasury and the European Central Bank and the exchange rates of the Bank for International Settlements, from 1985 to June 2025, and compare it with the rise in gilt yields of January 2025.

## The Yield Rose 1.17 Points in Four Trading Days

On Thursday 22 September 2022 the Bank of England [raised Bank Rate by 0.5 percentage points to 2.25%](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2022/september-2022){:target="_blank"} and voted to start selling the gilts it had bought in earlier years. The next day Kwasi Kwarteng, chancellor since 6 September, presented [The Growth Plan](https://www.gov.uk/government/publications/the-growth-plan-2022-documents/the-growth-plan-2022-html){:target="_blank"}, whose tax measures added up to £44.8 billion a year by the fiscal year 2026-27. The Institute for Fiscal Studies [called it](https://ifs.org.uk/articles/mini-budget-response){:target="_blank"} "the biggest package of tax cuts in 50 years", presented "without accompanying forecasts from the Office for Budget Responsibility". Gilt yields at three maturities in the autumn of 2022, and the 10-year yield next to those of the United States and the euro area in the second tab:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2022-08-01", end_date="2022-11-30")

# the Bank of England's fitted curve of gilt yields, per maturity
curve = fixedincome.get_bank_of_england_yield_curve()
gilts = curve[["30Y", "20Y", "10Y"]]

economics = Economics(start_date="2022-08-01", end_date="2022-11-30")

# the 10-year yields the issuers publish each day
ten_year = economics.get_long_term_interest_rate(period="daily")
ten_year = ten_year[["United Kingdom", "United States", "Euro Area"]]
ten_year.index = ten_year.index.astype(str)

# the rise between 21 and 27 September 2022, in points
rise = ten_year.loc["2022-09-27"] - ten_year.loc["2022-09-21"]
```
{% endcapture %}
{% include ft-chart.html id="gilt-yields" src="/assets/data/article-charts.json" label="30-year, 20-year and 10-year gilt yields from August to November 2022, and the 10-year government bond yields of the United Kingdom, the United States and the euro area" code=code_yields mcp="What were the 10-year, 20-year and 30-year spot yields on the Bank of England nominal gilt yield curve on each day from 1 August 2022 to 30 November 2022, and how much did the daily 10-year government bond yields of the United Kingdom, the United States and the euro area rise between 21 September 2022 and 27 September 2022?" %}

**The 20-year yield went from 3.70% on 21 September to 4.87% on 27 September, a rise of 1.17 percentage points in four trading days.** The largest four-day rise before it since 1985 was 0.83 points, in the week of September 1992 in which the pound left the European exchange rate mechanism.

Yields had been rising all year, from 1.31% on 4 January, and they were rising elsewhere too. The second tab shows how much of these four days was British. The 10-year yield of the United Kingdom rose 1.09 points between 21 and 27 September, that of the United States 0.46 points and that of the euro area 0.37 points. So somewhat less than half a point can be put down to the rest of the world, where central banks were raising rates as well, and the rest belongs to the United Kingdom.

## A Fall of 0.85 Points Was 11 Times an Ordinary Day

A move of half a point means little without knowing what is normal for the market it happens in. One way to compare days is to divide each change by the standard deviation of the 252 daily changes before it, which gives the move in units of what was an ordinary day over the year before. Each day's change of the 20-year yield in September and October 2022 in those units, and the largest daily change of each year since 1985 in the second tab:

{% capture code_moves %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, FixedIncome

fixedincome = FixedIncome(start_date="1985-01-01", end_date="2024-12-31")

twenty = fixedincome.get_bank_of_england_yield_curve()["20Y"].dropna()
twenty.index = twenty.index.astype(str)

# each daily change against the volatility of the 252 changes before it
econometrics = Econometrics(data=twenty.loc["2020-01-02":"2022-12-30"].to_frame("20-year gilt yield"), changes="difference")

moves = econometrics.get_move_significance()
moves.index = moves.index.astype(str)
in_volatility = moves["Volatility Multiple"]["20-year gilt yield"].loc["2022-09-01":"2022-10-31"]

# the largest daily change of each year, leaving out changes across a hole in the history
days_apart = pd.Series(pd.to_datetime(twenty.index), index=twenty.index).diff().dt.days
change = twenty.diff()[days_apart <= 7]
largest_per_year = change.abs().groupby(change.index.str[:4]).max()
```
{% endcapture %}
{% include ft-chart.html id="gilt-moves" src="/assets/data/article-charts.json" label="Daily changes of the 20-year gilt yield in units of volatility in September and October 2022, and the largest daily change of each year from 1985 to 2024" code=code_moves mcp="How significant was each daily move of the 20-year spot yield on the Bank of England nominal gilt yield curve between 1 September 2022 and 31 October 2022, measured as the change in units of its trailing 252-day volatility, and what was the largest daily change of that yield in each year from 1985 to 2024?" %}

The three days after the budget each came to between 3.1 and 5.6 times an ordinary day. **The fall of 28 September was 11.2 times the usual daily move of the year before, and at 0.85 points it was the largest daily change since 1985.**

Further out on the curve it was larger still, as the 30-year yield fell 1.13 points that day. For the 20-year yield the largest fall before it was 0.49 points on 6 March 2009, the day after the Bank of England announced its first purchases of gilts, and the next largest multiple is 9.2, on 6 May 1997, when the government handed the setting of interest rates to the Bank.

In 29 of the 40 years from 1985 to 2024 the largest daily change of the year stayed below 0.25 points. Anyone who had sized a position or a collateral buffer on that history was prepared for a different market than the one of September 2022.

## Index-Linked Yields Rose 1.70 Points, More Than Conventional Ones

The gilts that moved most were the ones pension funds own. A British pension scheme that has promised a pension linked to wages and prices owes payments for decades ahead, and it hedges them with long-dated and index-linked gilts, which pay a return on top of inflation. Many schemes did this through liability-driven investment funds, which hedge more than the money put in. In the words of the Bank of England's [Financial Stability Report](https://www.bankofengland.co.uk/financial-stability-report/2022/december-2022){:target="_blank"} of December 2022, such a fund buys gilts and "is then able to use these gilts as collateral to borrow more cash, and purchase additional gilts". The report puts the money invested this way at over £1 trillion.

The borrowing is what turns a fall in price into a need for cash. When yields rise the gilts are worth less, the lender asks for more collateral, and a fund that can't get cash from its pension schemes in time has to sell gilts. The 20-year yield of conventional and of index-linked gilts, and the gap between the two in the second tab:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2022-08-01", end_date="2022-11-30")

# conventional gilts: the nominal 20-year spot yield
nominal = fixedincome.get_bank_of_england_yield_curve()["20Y"]
nominal.index = nominal.index.astype(str)

economics = Economics(start_date="2022-08-01", end_date="2022-11-30")

# index-linked gilts: the real 20-year spot yield
real = economics.get_real_yield_curve(countries="United Kingdom")["United Kingdom"]["20Y"]
real.index = real.index.astype(str)

yields = pd.DataFrame({"Nominal": nominal, "Real": real}).dropna()
yields["Gap"] = yields["Nominal"] - yields["Real"]

# the change between 21 and 27 September 2022, in points
change = yields.loc["2022-09-27"] - yields.loc["2022-09-21"]
```
{% endcapture %}
{% include ft-chart.html id="gilt-real" src="/assets/data/article-charts.json" label="20-year yields of conventional and index-linked gilts from August to November 2022, and the gap between them" code=code_real mcp="What were the 20-year spot yield on the Bank of England nominal gilt curve and the 20-year real yield of UK index-linked gilts on each day from 1 August 2022 to 30 November 2022, and how much did each of them change between 21 September 2022 and 27 September 2022?" %}

**The 20-year yield of index-linked gilts rose from -0.14% on 21 September to 1.56% on 27 September, 1.70 percentage points, against 1.17 points for conventional gilts.**

The gap between the two is the inflation at which both bonds pay the same, and it fell 0.53 points in four trading days. A budget of tax cuts gives no reason to expect half a point less inflation for 20 years. My reading is that the gap fell because index-linked gilts were being sold by holders who had no choice, in a market where pension funds are the main owners and few others stand ready to buy. The yields show the timing of that and can't prove the cause, but the Bank's own account points the same way. In his [letter to Parliament's Treasury Committee](https://www.bankofengland.co.uk/-/media/boe/files/letter/2022/october/letter-from-jon-cunliffe-ldi-5-october-2022.pdf){:target="_blank"} of 5 October 2022, deputy governor Jon Cunliffe wrote that on the evening of 27 September several fund managers told the Bank that "multiple LDI funds were likely to fall into negative net asset value" and would have to start winding up the next morning.

The market could not have absorbed what the funds needed to sell. According to the letter, what the Bank heard from them on 26 September implied sales of "at least £50 billion" of long-term gilts in a short time, where the market in those maturities traded "just £12 billion per day". The funds had also prepared for less, because their stress tests "assumed a maximum of a 100 basis point move" over such a short period.

## The Pound Fell to $1.06, the Lowest Since March 1985

The currency fell together with the bonds, which is unusual for a rich country. Higher yields normally draw money in and support a currency. When both fall at once, investors want less of everything the country issues, and that is the pattern of an emerging market that has lost its lenders, [as Mexico found in December 1994](/articles/tequila-crisis-1994). Dollars per pound through 2022, and the pound against the dollar and the euro around the budget in the second tab:

{% capture code_pound %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1971-01-01", end_date="2022-12-31")

# the BIS gives each currency per US dollar
rates = economics.get_exchange_rates(period="daily")[["United Kingdom", "Euro Area"]]
rates.index = rates.index.astype(str)

dollars_per_pound = (1 / rates["United Kingdom"]).dropna()
euros_per_pound = (rates["Euro Area"] / rates["United Kingdom"]).dropna()

# the last day before 28 September 2022 with a pound this low
low = dollars_per_pound.loc["2022-09-28"]
earlier = dollars_per_pound.loc[:"2022-09-27"]
last_time = earlier[earlier <= low].index[-1]

# both rates around the budget, with 21 September 2022 at 100
pound = pd.DataFrame({"In US dollars": dollars_per_pound, "In euros": euros_per_pound}).loc["2022-09-01":"2022-10-31"].dropna()
pound = pound / pound.loc["2022-09-21"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gilt-pound" src="/assets/data/article-charts.json" label="US dollars per pound in 2022, and the pound in dollars and in euros in September and October 2022" code=code_pound mcp="What was the daily exchange rate of the British pound against the US dollar according to the BIS from 3 January 2022 to 30 December 2022, on which day in 2022 was the pound lowest, when had it last been that low before, and how did the pound move against the euro between 21 September 2022 and 28 September 2022?" %}

**The pound fell 6.6% between 21 and 28 September, to $1.0597, its lowest daily rate since 6 March 1985.** Against the euro it lost 3.2% over the same days, so about half of the move was the dollar rising against everything, as it had done all year. Between 3 January and 21 September the pound had already lost 15.9% against the dollar.

The currency recovered first. By 5 October the pound was back at its level of 21 September against both the dollar and the euro, while the 20-year yield was at 4.30%, 0.60 points above where it had been before the budget. The gilt market had a problem of its own by then. Leveraged holders were still selling into October, and the currency market has no holders who are forced out in the same way.

## The Bank Bought £19.3 Billion and the Tax Cuts Were Withdrawn

Late in the morning of 28 September the Bank of England [announced](https://www.bankofengland.co.uk/news/2022/september/bank-of-england-announces-gilt-market-operation){:target="_blank"} that it would buy long-dated gilts until 14 October, because "were dysfunction in this market to continue or worsen, there would be a material risk to UK financial stability". It offered to buy up to £5 billion per auction of gilts with more than 20 years to run, and postponed the gilt sales it had decided on six days before. A central bank that was raising rates against inflation was buying bonds again, which is why the end date was part of the announcement. Bank Rate and the two-year swap rate, which is roughly the average Bank Rate the market expects over two years:

{% capture code_bank_rate %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2022-08-01", end_date="2022-12-30")

# the two-year overnight index swap rate on SONIA
swap = fixedincome.get_bank_of_england_yield_curve(curve="ois")["2Y"]
swap.index = swap.index.astype(str)

economics = Economics(start_date="2022-08-01", end_date="2022-12-30")

# Bank Rate on each day
bank_rate = economics.get_central_bank_policy_rate(period="daily")["United Kingdom"]
bank_rate.index = bank_rate.index.astype(str)

rates = pd.DataFrame({"Two-year swap rate": swap, "Bank Rate": bank_rate}).dropna()
```
{% endcapture %}
{% include ft-chart.html id="gilt-bank-rate" src="/assets/data/article-charts.json" label="Bank Rate and the two-year overnight index swap rate from August to December 2022" code=code_bank_rate mcp="What was the 2-year spot rate on the Bank of England overnight index swap curve on each day from 1 August 2022 to 30 December 2022, and what was the Bank of England policy rate according to the BIS on the same days?" %}

**The two-year swap rate rose from 4.39% on 21 September to 5.79% on 27 September, with Bank Rate at 2.25%.** The market expected the Bank to answer the tax cuts with much higher rates, which is the other half of the rise in gilt yields. Bank Rate peaked at 5.25% in August 2023, so the rates priced in on that day never came.

The purchases stayed small. The Bank [bought £19.3 billion in total](https://www.bankofengland.co.uk/news/2023/january/boe-completes-unwind-of-recent-financial-stability-gilt-purchases){:target="_blank"}, where 13 auctions of £5 billion would have allowed £65 billion.

The end date did weigh on the market, however. On Monday 10 October, four days before the last auction, the 20-year yield rose 0.33 points and the index-linked one 0.75 points, its largest daily rise since 1985. The Bank doubled the auction size that day and included index-linked gilts from 11 October, and it still stopped on 14 October as it had said it would.

The same day Kwarteng left office. On 17 October his successor Jeremy Hunt [withdrew measures](https://www.gov.uk/government/speeches/chancellor-statement-17-october){:target="_blank"} that would "raise around £32 billion every year", and the 20-year yield fell 0.37 points. Prime minister Liz Truss announced her resignation on 20 October. On 27 October the yield was back below its level of 22 September, and by 12 January 2023 the Bank had sold everything it had bought, at a profit of £3.8 billion.

The two interventions did different work, in my reading. The purchases gave the funds 13 trading days to raise cash from their pension schemes and to sell in an orderly way, and according to a [speech by the Bank's Sarah Breeden](https://www.bankofengland.co.uk/speech/2022/november/sarah-breeden-speech-at-isda-aimi-boe-on-nbfi-and-leverage){:target="_blank"} they raised over £40 billion in that time. The lower yields came from the reversal of the budget.

## Then and Now: In 2025 Yields Went Higher and Nothing Broke

The level of yields that looked like a crisis in 2022 came back later, and was passed. The 20-year yield from January 2022 to June 2025, and its daily changes in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2022-01-04", end_date="2025-06-30")

twenty = fixedincome.get_bank_of_england_yield_curve()["20Y"].dropna()
twenty.index = twenty.index.astype(str)

# the change from one trading day to the next, in points
change = twenty.diff()

# days with a move of at least a quarter of a point, in 2022 and afterwards
large_2022 = (change.loc["2022-09-23":"2022-10-31"].abs() >= 0.00245).sum()
large_later = (change.loc["2023-01-03":"2025-06-30"].abs() >= 0.00245).sum()
largest_later = change.loc["2023-01-03":"2025-06-30"].abs().max()
```
{% endcapture %}
{% include ft-chart.html id="gilt-then-now" src="/assets/data/article-charts.json" label="The 20-year gilt yield from January 2022 to June 2025, and its daily changes" code=code_then_now mcp="What was the 20-year spot yield on the Bank of England nominal gilt yield curve on each day from 4 January 2022 to 30 June 2025, on which day was it highest, and what were its largest daily changes between 3 January 2023 and 30 June 2025?" %}

The 2022 high of 5.04%, reached on 12 October, was passed on 3 October 2023. Between 2 December 2024 and 14 January 2025 the yield rose from 4.73% to 5.44%, and on 22 May 2025 it stood at 5.57%, its highest since May 1998.

**Between January 2023 and June 2025 the largest daily change was 0.22 points, and on none of those 629 trading days did the yield move 0.25 points, against 7 of the 27 trading days from 23 September to 31 October 2022.** The Bank's Financial Policy Committee [recorded in April 2025](https://www.bankofengland.co.uk/financial-policy-committee-record/2025/april-2025){:target="_blank"} that markets "had remained orderly" in January and that there was "no evidence of stress or amplification in non-bank financial institutions".

The rise of the winter of 2024 was slower. It took 28 trading days for 0.71 points, where 2022 took four days for 1.17.

Next to that, the funds held more collateral. In March 2023 the committee [had judged](https://www.bankofengland.co.uk/financial-policy-summary-and-record/2023/march-2023){:target="_blank"} that they "should be resilient to a yield shock of around 250 basis points, at a minimum", against the 100 basis points their tests had assumed before.

Yields of 5% and more did little harm in 2025, and the damage in 2022 came from how fast they moved compared with the cash that leveraged holders could raise in a few days. For a bond market I would therefore watch the daily change of long yields in units of its own volatility, and the gap between conventional and index-linked yields, which fell by half a point when holders were forced to sell. The 250 basis points are sized on 2022. A move that is faster than that one, or one that starts with holders who are not covered by the rule, would test the market again.

### Data and method

**Source:** the Bank of England's daily yield curve estimates for conventional gilts (nominal spot rates), index-linked gilts (real spot rates) and overnight index swaps on SONIA, of which the 20-year nominal and real rates run from 1985 to June 2025; the daily 10-year yields published by the Bank of England, the U.S. Department of the Treasury and the European Central Bank, August to November 2022; the daily bilateral exchange rates of the Bank for International Settlements, 1971 to 2022, and its daily central bank policy rates.

**How the series is built:** the Bank fits a smooth curve to the prices of all gilts each day and publishes the zero-coupon rate per maturity, continuously compounded. The real curve is fitted to index-linked gilts, which pay the Retail Prices Index. The two-year swap rate comes from the Bank's curve of overnight index swaps. The exchange rates are one reference rate per day in national currency per US dollar.

**What I did to it:** I took the 20-year rate as the long yield because its history reaches back to 1985 (the published 30-year rate starts in 2016), calculated daily and four-day changes in percentage points, and left out the changes across the two holes in the 20-year history (1985 to 1986 and 1991 to 1992). I divided each daily change by the standard deviation of the 252 changes before it, subtracted the real from the nominal yield, inverted the BIS rate to dollars per pound, divided the euro's dollar rate by the pound's to get euros per pound, and rebased both to 21 September 2022.

**Limits:** fitted curves differ by a few hundredths of a point from the yields of single gilts quoted in the market, and the Bank of England's own documents give the rise in the 30-year yield as 130 to 160 basis points, depending on the days and the bond. Daily closing values hide the moves within a day, which were larger on 26 to 28 September. A move in units of volatility compares days and is not a probability. Nothing here comes from the accounts of pension funds: the amounts they had to sell and the collateral they held are taken from the Bank of England documents linked in the text.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Fixed income docs](/projects/financetoolkit/docs/fixedincome), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jon Cunliffe, "[Letter to the Chair of the Treasury Committee](https://www.bankofengland.co.uk/-/media/boe/files/letter/2022/october/letter-from-jon-cunliffe-ldi-5-october-2022.pdf){:target="_blank"}" (Bank of England, 5 October 2022), the Bank's day-by-day account of the week. Sarah Breeden, "[Risks from leverage: how did a small corner of the pensions industry threaten financial stability?](https://www.bankofengland.co.uk/speech/2022/november/sarah-breeden-speech-at-isda-aimi-boe-on-nbfi-and-leverage){:target="_blank"}" (speech, 7 November 2022), on the pooled funds at the centre of it. Gabor Pinter, "[An anatomy of the 2022 gilt market crisis](https://www.bankofengland.co.uk/working-paper/2023/an-anatomy-of-the-2022-gilt-market-crisis){:target="_blank"}" (Bank of England Staff Working Paper No. 1,019, 2023), which finds from transaction data that the firms with more repo and swap exposure sold more gilts.

{% include ft-charts-script.html %}
