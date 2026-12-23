---
title: "UK Gilt Crisis 2022: The Largest Yield Moves Since 1985"
seo_title: "UK Gilt Crisis 2022 Explained: Mini-Budget and Pension Funds"
date: 2029-07-03 15:00:00 +0200
last_modified_at: 2028-05-23
permalink: /articles/uk-gilt-crisis-2022
excerpt: "A budget of tax cuts in September 2022 shook the market for British government bonds, and the investors caught out worst were the pension funds that held the safest ones."
description: "The UK gilt crisis of 2022 explained: the 20-year yield rose 1.17 points in four days around the mini-budget and fell 0.85 points when the Bank of England stepped in."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 2022 a new British government presented a budget of tax cuts. Within days the market for its bonds was in trouble, and the Bank of England had to step in."
cover:
  image: /assets/images/articles/uk-gilt-crisis-2022/cover.jpg
  alt: "A large white stone government building with corner towers and rows of columns on a street corner in London, with traffic lights, a red bus and pedestrians in front of it."
  credit: "Government Offices Great George Street in London, the building of HM Treasury, October 2011, photo by Carlos Delgado, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Government_Offices_Great_George_Street.jpg"
  position: "50% 45%"
  creator: "Carlos Delgado"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In the first week of September 2022 Britain got a new prime minister, Liz Truss, and a new chancellor, Kwasi Kwarteng. Inflation was high, the Bank of England was raising interest rates to bring it down, and the new government wanted growth, which it planned to get with lower taxes. What followed over the next few weeks shook the market for British government bonds, known as gilts, harder than anything in the Bank of England's daily records, which start in 1985. This is the story of how a budget turned into a crisis, and of why the investors who held the safest bonds for the longest time ended up in the most trouble.

## A Budget Without a Forecast

On the day before the budget the Bank of England raised its interest rate, known as Bank Rate, again and decided to start selling the gilts it had bought in earlier years. The next day, a Friday, Kwarteng presented what the government called The Growth Plan and what everybody else soon called the mini-budget. It cut taxes by about £45 billion a year, including the top rate of income tax, and it came without the usual forecast from the Office for Budget Responsibility, the independent body that checks whether the sums add up. The Institute for Fiscal Studies called it "the biggest package of tax cuts in 50 years".[^ifs] Investors were left to work out how it would be paid for, and the gilt market gave its answer:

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

**Within four trading days the 20-year yield rose by more than a full percentage point.**

A gilt's yield is the return a buyer locks in, and it rises when the price of the bond falls. Yields had been going up all year, in America and Europe as well, as central banks everywhere raised rates against inflation. What was different after the budget was that British yields rose far faster than the rest. The 10-year yield in the United States and the euro area rose too, but by less than half as much as the British one. The largest four-day rise before it came in September 1992, the week the pound was forced out of the European exchange rate mechanism.

## Pension Funds Had Borrowed Against Their Gilts

The bonds that moved most were the ones British pension funds own. A pension scheme that has promised its members an income for decades ahead protects itself against changes in interest rates and inflation, which is known as hedging. It does that with long-dated gilts, which are repaid many years from now, and with index-linked gilts, which pay a return on top of inflation. Many schemes did this through liability-driven investment funds, or LDI funds, which use the gilts they buy as collateral, a pledge to the lender, to borrow cash and buy more gilts. That way a scheme could hedge more than the money it put in, and the Bank of England put the amount invested in this way at over a trillion pounds.[^fsr]

The borrowing is what turned a fall in prices into a scramble for cash. When yields rise the gilts are worth less, the lender asks for more collateral, and a fund that can't get money from its pension schemes in time has to sell gilts, which pushes yields up further and starts the next round. The selling showed most clearly in the gilts that pension funds own more of than anyone else:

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

**Index-linked gilts were hit hardest, which a budget of tax cuts can't explain.**

The gap between the yields of the two kinds of gilt is the rate of inflation at which both pay the same. That gap fell by about half a point in those four days, as if investors had suddenly come to expect less inflation over the next twenty years. My reading is that the gap fell because index-linked gilts were being sold by holders who had no choice, in a market where pension funds are the main owners and few others stand ready to buy. The yields show the timing and can't prove the cause, but the Bank's own account points the same way. On the evening of the fourth day several fund managers told the Bank that "multiple LDI funds were likely to fall into negative net asset value" and would have to start winding up the next morning.[^cunliffe] The funds needed to sell at least £50 billion of long-term gilts, in a market where about £12 billion of them changed hands on a normal day. Their stress tests had not allowed for a move this large.

## The Pound Fell Together With the Bonds

Higher yields normally draw money into a rich country and support its currency. This time the pound fell together with the bonds, which is the pattern of an emerging market that has lost its lenders, [as Mexico found in December 1994](/articles/tequila-crisis-1994). The pound had been weak all year, and the budget pushed it lower still:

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

**On the day the Bank of England stepped in, the pound was worth fewer dollars than at any time since 1985.**

Part of that was the dollar, which rose against almost every currency in 2022 as American rates went up, and against the euro the pound lost about half as much. The currency was also the first to recover. By early October it was back where it had been before the budget, while gilt yields were well above their level of that week. The bond market had a problem that the currency market did not have, which was holders who were forced to sell.

## The Bank of England Stepped In

On the Wednesday morning after the budget the Bank announced that it would buy long-dated gilts until the middle of October, because "were dysfunction in this market to continue or worsen, there would be a material risk to UK financial stability".[^boe] It also postponed the gilt sales it had decided on only six days before. A central bank that was raising rates against inflation was buying bonds again, which is why the announcement came with an end date. To compare days from different years, each day's move can be divided by the size of an ordinary daily move in the year before it. Measured that way, this was the market's reply:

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

**That Wednesday the 20-year yield fell about eleven times as far as on an ordinary day, the largest daily move since 1985.**

Nothing in the record came close, not the day in March 2009 after the Bank first announced it would buy gilts during the financial crisis, and not the day in May 1997 when the new Labour government handed the setting of interest rates to the Bank. In most years from 1985 to 2021, even the largest daily move of the year had stayed below a quarter of a point. Anyone who had based the size of a position or of a collateral buffer on that history was prepared for a very different market from the one of September 2022.

## The Higher Rates Never Came

The purchases bought time, but the budget was still there. Traders expected the Bank to answer the tax cuts with much higher interest rates, and the two-year swap rate, which is roughly the average Bank Rate the market expects over the next two years, shot up while the Bank itself had not moved:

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

**In the days after the budget the market priced in a higher Bank Rate than the Bank ever went on to set.**

Next to the forced selling, that expectation was the other half of the rise in gilt yields. Bank Rate did go up, to a peak of 5.25% in the summer of 2023, but the rates priced in during that week never came.

In the end the Bank bought far less than it had offered, a little over £19 billion.[^unwind] The end date did weigh on the market. A few days before the last purchase yields jumped again, index-linked ones the most, and the Bank widened the scheme to index-linked gilts. It still stopped on the day it had said it would.

That same day Kwarteng left office. His successor, Jeremy Hunt, reversed most of the tax cuts three days later, and Liz Truss announced her resignation within the week, after about six weeks as prime minister. By the end of October the 20-year yield was back below where it had been the day before the budget, and by January 2023 the Bank had sold every gilt it bought, at a profit. In my reading the two interventions did different work. The purchases gave the pension funds a few weeks to raise cash from their schemes and to sell in an orderly way, and the lower yields came from the reversal of the budget.

## Then and Now: Higher Yields Without a Crisis

Long gilt yields kept climbing after the autumn of 2022, only far more slowly:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2022-01-04", end_date="2025-12-31")

twenty = fixedincome.get_bank_of_england_yield_curve()["20Y"].dropna()
twenty.index = twenty.index.astype(str)

# the change from one trading day to the next, in points
change = twenty.diff()

# days with a move of at least a quarter of a point, in 2022 and afterwards
large_2022 = (change.loc["2022-09-23":"2022-10-31"].abs() >= 0.00245).sum()
large_later = (change.loc["2023-01-03":"2025-12-31"].abs() >= 0.00245).sum()
largest_later = change.loc["2023-01-03":"2025-12-31"].abs().max()
```
{% endcapture %}
{% include ft-chart.html id="gilt-then-now" src="/assets/data/article-charts.json" label="The 20-year gilt yield from January 2022 to December 2025, and its daily changes" code=code_then_now mcp="What was the 20-year spot yield on the Bank of England nominal gilt yield curve on each day from 4 January 2022 to 31 December 2025, on which day was it highest, and what were its largest daily changes between 3 January 2023 and 31 December 2025?" %}

**The yield went higher than in 2022, slowly enough for the market to carry it.**

The 2022 high was passed in the autumn of 2023. Yields rose sharply again over six weeks around the turn of 2025, and the Bank's Financial Policy Committee recorded that markets had stayed orderly, with no sign that pension funds or other investors outside the banks had made the move worse.[^fpc2025] By early September 2025 the 20-year yield was at its highest since 1998, a little over 5.7%. In December 2025 it stood at 5.2%. From the start of 2023 to the end of 2025 it did not move by as much as a quarter of a point on any single day.

Next to that, the funds hold far more collateral. In March 2023 the committee judged that they should be able to withstand a rise in yields of at least 2.5 percentage points, while their earlier stress tests had assumed one point.[^fpc2023]

The damage in 2022 came from how fast yields moved compared with the cash that leveraged holders could raise in a few days. In a bond market I would therefore watch how far long yields move in a day compared with an ordinary day. I would also watch the gap between ordinary and index-linked yields, which narrowed sharply when holders were forced to sell. The new buffer is based on 2022, and a faster move, or one that starts with holders the rule does not cover, would test the market again.

[^ifs]: [Institute for Fiscal Studies, response to the mini-budget, 23 September 2022](https://ifs.org.uk/articles/mini-budget-response){:target="_blank"}
[^fsr]: [Bank of England, Financial Stability Report, December 2022](https://www.bankofengland.co.uk/financial-stability-report/2022/december-2022){:target="_blank"}
[^cunliffe]: [Jon Cunliffe, letter to the Treasury Committee, 5 October 2022](https://www.bankofengland.co.uk/-/media/boe/files/letter/2022/october/letter-from-jon-cunliffe-ldi-5-october-2022.pdf){:target="_blank"}
[^boe]: [Bank of England, gilt market operation, 28 September 2022](https://www.bankofengland.co.uk/news/2022/september/bank-of-england-announces-gilt-market-operation){:target="_blank"}
[^unwind]: [Bank of England, completion of the unwind of the gilt purchases, January 2023](https://www.bankofengland.co.uk/news/2023/january/boe-completes-unwind-of-recent-financial-stability-gilt-purchases){:target="_blank"}
[^fpc2023]: [Bank of England, Financial Policy Committee record, March 2023](https://www.bankofengland.co.uk/financial-policy-summary-and-record/2023/march-2023){:target="_blank"}
[^fpc2025]: [Bank of England, Financial Policy Committee record, April 2025](https://www.bankofengland.co.uk/financial-policy-committee-record/2025/april-2025){:target="_blank"}

### Data and method

**Source:** the Bank of England's daily yield curve estimates for conventional gilts (nominal spot rates), index-linked gilts (real spot rates) and overnight index swaps on SONIA, of which the 20-year nominal rate runs from 1985 to December 2025; the daily 10-year yields published by the Bank of England, the U.S. Department of the Treasury and the European Central Bank, August to November 2022; the daily bilateral exchange rates of the Bank for International Settlements, 1971 to 2022, and its daily central bank policy rates.

**How the series is built:** the Bank fits a smooth curve to the prices of all gilts each day and publishes the zero-coupon rate per maturity, continuously compounded. The real curve is fitted to index-linked gilts, which pay the Retail Prices Index. The two-year swap rate comes from the Bank's curve of overnight index swaps. The exchange rates are one reference rate per day in national currency per US dollar.

**What I did to it:** I took the 20-year rate as the long yield because its history reaches back to 1985 (the published 30-year rate starts in 2016), calculated daily and four-day changes in percentage points, and left out the changes across the two holes in the 20-year history (1985 to 1986 and 1991 to 1992). I divided each daily change by the standard deviation of the 252 changes before it, subtracted the real from the nominal yield, inverted the BIS rate to dollars per pound, divided the euro's dollar rate by the pound's to get euros per pound, and rebased both to 21 September 2022.

**Limits:** fitted curves differ by a few hundredths of a point from the yields of single gilts quoted in the market, and the Bank of England's own documents give the rise in the 30-year yield as 130 to 160 basis points, depending on the days and the bond. Daily closing values hide the moves within a day, which were larger on 26 to 28 September. A move in units of volatility compares days and is not a probability. Nothing here comes from the accounts of pension funds: the amounts they had to sell and the collateral they held are taken from the Bank of England documents in the notes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Fixed income docs](/projects/financetoolkit/docs/fixedincome), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jon Cunliffe, "[Letter to the Chair of the Treasury Committee](https://www.bankofengland.co.uk/-/media/boe/files/letter/2022/october/letter-from-jon-cunliffe-ldi-5-october-2022.pdf){:target="_blank"}" (Bank of England, 5 October 2022), the Bank's day-by-day account of the week. Sarah Breeden, "[Risks from leverage: how did a small corner of the pensions industry threaten financial stability?](https://www.bankofengland.co.uk/speech/2022/november/sarah-breeden-speech-at-isda-aimi-boe-on-nbfi-and-leverage){:target="_blank"}" (speech, 7 November 2022), on the pooled funds at the centre of it. Gabor Pinter, "[An anatomy of the 2022 gilt market crisis](https://www.bankofengland.co.uk/working-paper/2023/an-anatomy-of-the-2022-gilt-market-crisis){:target="_blank"}" (Bank of England Staff Working Paper No. 1,019, 2023), which finds from transaction data that the firms with more repo and swap exposure sold more gilts.

{% include ft-charts-script.html %}
