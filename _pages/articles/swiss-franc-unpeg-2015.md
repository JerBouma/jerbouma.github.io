---
title: "The Swiss Franc's 2015 Unpegging: 16.8% in One Day"
seo_title: "Swiss Franc 2015 Unpeg: Why the SNB Dropped the Euro Floor"
date: 2030-07-16 15:00:00 +0200
last_modified_at: 2029-01-30
permalink: /articles/swiss-franc-unpeg-2015
excerpt: "For three years Switzerland's central bank held the franc down against the euro, and one January morning in 2015 it let go without warning."
description: "The Swiss franc unpeg of 2015 explained: the SNB ended its floor of 1.20 per euro, the franc rose 16.8% in a day, and the policy rate went to -0.75% for seven years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For more than three years the Swiss National Bank promised to buy euros without limit to keep the franc weak. Four weeks after repeating the promise it stopped, without warning."
cover:
  image: /assets/images/articles/swiss-franc-unpeg-2015/cover.jpg
  alt: "The pale stone front of the Swiss National Bank in Bern, with a curved gable, tall windows and two trees on the square in front of it under a blue sky."
  credit: "Swiss National Bank in Bern, photo by Robbie Conceptuel, 30 September 2024, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Schweizerische_Nationalbank_Swiss_National_Bank_in_Bern_by_Robbie_Conceptuel.png"
  position: "50% 45%"
  creator: "Robbie Conceptuel"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the summer of 2011 the euro area's debt crisis was spreading from Greece to Italy and Spain, and investors who wanted out of the euro looked for somewhere safe to keep their money. Many of them chose the Swiss franc. Switzerland has a long record of low inflation and a government that borrows little, and in a crisis its currency is where money tends to go. For Swiss exporters, who sell much of what they make in the euro area, that popularity was a real problem, because every rise in the franc made their goods dearer there.

This is the story of how the Swiss National Bank held the franc down, why it stopped on a winter morning in 2015, and what that morning cost. I follow it from 2011 to 2022 with the daily exchange rates and policy rates of the Bank for International Settlements, the World Bank's reserve figures and the OECD's series for prices, output, bond yields and share prices, and the franc itself up to the end of 2025.

## Switzerland Drew a Line Under the Euro

By August 2011 a euro bought more than a third fewer francs than four years earlier, before the financial crisis. Early in September the central bank said it would "no longer tolerate a EUR/CHF exchange rate below the minimum rate of CHF 1.20" and that it was "prepared to buy foreign currency in unlimited quantities", naming "the risk of a deflationary development" as its reason.[^snb2011] The price of a euro in francs jumped the same day, and then hardly moved:

{% capture code_floor %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2022-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# francs per euro from the two dollar rates
francs_per_euro = (rates["Switzerland"] / rates["Euro Area"]).dropna()

# the change of the franc's value in euros on 15 January 2015
euros_per_franc = 1 / francs_per_euro
on_15_january = euros_per_franc.loc["2015-01-15"] / euros_per_franc.loc["2015-01-14"] - 1

# the lowest and highest rate while the minimum applied
floor = francs_per_euro.loc["2011-09-06":"2015-01-14"]
lowest, highest = floor.min(), floor.max()

six_years = francs_per_euro.loc["2011-01-03":"2016-12-30"]
january_2015 = francs_per_euro.loc["2015-01-02":"2015-01-30"]

# the same rate up to the end of 2025
recent = Economics(start_date="2011-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
recent.index = recent.index.astype(str)
up_to_2025 = (recent["Switzerland"] / recent["Euro Area"]).dropna().loc["2011-01-03":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="chf-floor" src="/assets/data/article-charts.json" label="Swiss francs per euro from 2011 to 2016, in January 2015 and from 2011 to 2025" code=code_floor mcp="What was the daily exchange rate of the Swiss franc and of the euro against the US dollar in the BIS data from 3 January 2011 to 31 December 2025, and how many Swiss francs did one euro cost on each day when the first is divided by the second?" %}

**On Thursday 15 January 2015 the bank gave up the minimum, and going by the one rate recorded for that day, the franc had gained about a sixth against the euro.**

Until that morning the promise had looked safe because of what the bank was defending. A central bank that keeps its currency strong, as Mexico did in the [peso crisis of 1994](/articles/tequila-crisis-1994), pays with dollars it can run out of. Switzerland was keeping its currency weak, and it paid for the euros it bought with francs, which it creates itself.

A week after the exit a euro cost less than one franc. The franc gave back part of the jump over the following years, but a euro never again cost 1.20 francs.

By December 2025 the franc had gone further still. At the end of that month a euro cost about 93 Swiss centimes, so a franc bought almost 30% more in euros than on the last day of the floor.

## Nobody Was Ready for That Morning

A month before the exit there was no hint of it. In December 2014 the bank introduced a negative interest rate on the money banks kept with it, so that banks would have to pay to leave part of it there, and in the same statement promised to enforce the minimum rate "with the utmost determination".[^snb2014] Investors took it at its word. Researchers who later studied the prices of options, contracts that investors use to bet on or insure against a move in the exchange rate, concluded that "the markets did not anticipate the discontinuation of the policy".[^options] On the day itself the franc made a move it had never come close to before:

{% capture code_move %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1999-01-01", end_date="2022-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the value of a franc in euros
euros_per_franc = (rates["Euro Area"] / rates["Switzerland"]).dropna().to_frame("Euros per franc")
euros_per_franc.index = pd.to_datetime(euros_per_franc.index)

# each daily change against the volatility of the 252 changes before it
econometrics = Econometrics(data=euros_per_franc, rounding=6)

significance = econometrics.get_move_significance()
significance.columns = significance.columns.get_level_values(0)
significance.index = significance.index.astype(str)

on_15_january = significance.loc["2015-01-15"]
on_6_september = significance.loc["2011-09-06"]

# the volatility itself, and the same move against the volatility before the floor
change = significance["Return"]
volatility = change.rolling(252).std().shift(1)
against_2011 = change.loc["2015-01-15"] / volatility.loc["2011-09-05"]

daily_changes = change.loc["2010-01-04":"2016-12-30"]
daily_volatility = volatility.loc["2010-01-04":"2016-12-30"]

# the same day against the dollar, which the franc was not tied to
dollars_per_franc = (1 / rates["Switzerland"]).dropna().to_frame("Dollars per franc")
dollars_per_franc.index = pd.to_datetime(dollars_per_franc.index)
econometrics_dollar = Econometrics(data=dollars_per_franc, rounding=6)

against_the_dollar = econometrics_dollar.get_move_significance()
against_the_dollar.index = against_the_dollar.index.astype(str)
against_the_dollar = against_the_dollar.loc["2015-01-15"]
```
{% endcapture %}
{% include ft-chart.html id="chf-move" src="/assets/data/article-charts.json" label="Daily change of the Swiss franc against the euro from 2010 to 2016, and the volatility of the 252 daily changes before each day" code=code_move mcp="How unusual was the one-day move of the Swiss franc against the US dollar on 15 January 2015 in the BIS daily exchange rates since 1999, measured in units of the volatility of the 252 daily changes before it, and how many Swiss francs did one euro cost on 14 and 15 January 2015 when the franc rate is divided by the euro rate?" %}

**Measured against the calm year before it, the move was so large that a risk model would have called it all but impossible.**

Banks and funds use volatility, the usual size of a day's move, to judge how much a position can lose. Under the floor the franc barely moved, so a model that looked back one year saw an almost riskless currency. The rise of that Thursday was about five times the largest daily rise of the franc since the euro began in 1999.

Before the floor the franc had been an ordinary, fairly lively currency, and measured against those livelier years the move looks far less extreme, although it was still far outside the franc's normal range.

## The Euro Was Dragging the Franc Down

Every euro the bank bought to keep the rate above the line was paid for with new francs and added to its reserves, the foreign money a central bank holds. Most of the buying came in 2012, when the euro crisis was at its worst:

{% capture code_reserves %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2022-12-31")

# total reserves including gold, from millions of dollars to dollars
reserves = economics.get_foreign_exchange_reserves(countries="Switzerland")["Switzerland"] * 1_000_000
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["2008":"2018"]

under_the_floor = reserves.loc["2014"] - reserves.loc["2011"]

# reserves in months of imports
import_cover = economics.get_reserves_import_cover(countries="Switzerland")["Switzerland"]
import_cover.index = import_cover.index.astype(str)
import_cover = import_cover.loc["2008":"2018"]

# the dollar value of a euro and of a franc, with 8 May 2014 at 100
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
in_dollars = pd.DataFrame({"Euro": 1 / rates["Euro Area"], "Swiss franc": 1 / rates["Switzerland"]}).dropna()
in_dollars = in_dollars.loc["2014-01-02":"2015-01-30"]
indexed = in_dollars / in_dollars.loc["2014-05-08"] * 100
```
{% endcapture %}
{% include ft-chart.html id="chf-reserves" src="/assets/data/article-charts.json" label="Foreign exchange reserves of Switzerland in US dollars and in months of imports from 2008 to 2018, and the dollar value of a euro and of a Swiss franc from January 2014 to January 2015" code=code_reserves mcp="What were the total foreign exchange reserves of Switzerland including gold at the end of each year from 2008 to 2018 according to the World Bank, and how many months of imports did they cover?" %}

**Under the floor Switzerland's reserves grew by about two thirds, to more than half a trillion dollars.**

In 2013 and much of 2014 the line defended itself and the reserves hardly changed. Then the euro started to fall against the dollar, by about 15% between the spring of 2014 and January 2015, while the European Central Bank prepared to buy government bonds, a programme it announced a week after the Swiss exit. Because the franc was tied to the euro, it fell too, and the Swiss bank said so on the day it let go: "The euro has depreciated considerably against the US dollar and this, in turn, has caused the Swiss franc to weaken against the US dollar."[^snb2015]

Its chairman, Thomas Jordan, gave the other half of the reason three months later. The minimum rate "could only be enforced through permanent currency interventions of rapidly increasing magnitude".[^jordan] Next to that, a promise to hold a currency down has no natural end, and announcing a date for the end in advance would only have invited more buying. My reading is that the bank weighed a loss on the reserves it had against a larger loss after another year of buying. The data can only show the size of the first of those losses.

## Holding Francs Started to Cost Money

With the floor gone, the bank turned to its other tool to make francs less attractive. On the morning of the exit it pushed its negative rate deeper, to -0.75%, before the first cut had been charged for a single day:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2022-12-31")

# the policy rate of the Swiss National Bank on each day
policy_rate = economics.get_central_bank_policy_rate(period="daily")["Switzerland"].dropna()
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["2008-01-02":"2022-12-30"]

# the days on which the rate changed
steps = policy_rate[policy_rate.diff() != 0]

# the yield on 10-year government bonds, monthly average
long_rate = economics.get_long_term_interest_rate(countries="Switzerland")["Switzerland"].dropna()
long_rate.index = long_rate.index.astype(str)
long_rate = long_rate.loc["2008-01":"2022-12"]

months_below_zero = (long_rate.loc["2015-01":"2021-12"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="chf-rate" src="/assets/data/article-charts.json" label="Policy rate of the Swiss National Bank and the yield on 10-year Swiss government bonds from 2008 to 2022" code=code_rate mcp="What was the central bank policy rate of Switzerland on each day from 2 January 2008 to 30 December 2022 according to the BIS, and what was the monthly long-term interest rate of Switzerland in the OECD data over the same years?" %}

**The jump in the currency took a day, and the negative rate stayed for more than seven years.**

The bond market followed the rate down, and for most of the years from 2015 to 2021 the Swiss government could borrow for ten years and be paid for it. For a pension fund or an insurer with promises to pay in francs, this was the lasting effect of that January: its future payments had to be valued at a rate below zero for years, which made them far more expensive to cover. The rate went up again only in the summer of 2022, when inflation across Europe had central banks raising rates.

## Prices Fell, the Economy Held and the Bank Took the Loss

A stronger franc makes imports cheaper and Swiss goods dearer abroad, and the shops felt it first:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2022-12-31")

# consumer prices against the same month a year before
prices = economics.get_consumer_price_index(countries="Switzerland")["Switzerland"].dropna()
prices.index = prices.index.astype(str)
inflation = prices.pct_change(12).loc["2013-01":"2017-12"]

# real GDP against the quarter before
growth = economics.get_gross_domestic_product_growth(countries="Switzerland")["Switzerland"].dropna()
growth.index = growth.index.astype(str)
growth = growth.loc["2013Q1":"2016Q4"]

# monthly share prices, with December 2014 at 100
shares = economics.get_share_prices(countries="Switzerland")["Switzerland"].dropna()
shares.index = shares.index.astype(str)
shares = shares.loc["2014-01":"2016-12"] / shares.loc["2014-12"] * 100
```
{% endcapture %}
{% include ft-chart.html id="chf-after" src="/assets/data/article-charts.json" label="Change in consumer prices of Switzerland on a year before from 2013 to 2017, change in real GDP on the quarter before from 2013 to 2016 and Swiss share prices from 2014 to 2016" code=code_after mcp="How did the OECD consumer price index of Switzerland change on the same month a year before from January 2013 to December 2017, what was the quarterly growth of real GDP of Switzerland from the first quarter of 2013 to the fourth quarter of 2016, and how did the monthly OECD share price index of Switzerland move from January 2014 to December 2016?" %}

**Prices in the shops fell for more than a year and a half, the very thing the floor had been meant to prevent.**

The fall in prices was mild, though. The economy shrank for one quarter, early in 2015, and was growing again the quarter after, so there was no recession. Share prices fell with the news but were back above their level of December 2014 within two months.

The clearest loss was the central bank's own. Its reserves are in euros, dollars and other currencies and its accounts are in francs, so a stronger franc lowered their value at once, and the bank reported a loss of about 23 billion francs for 2015.[^snbloss] Its accounts also show that the buying did not stop with the floor. The bank held more foreign currency at the end of 2015 than a year before, and on the day of the exit it had said it would "remain active in the foreign exchange market".[^snb2015] It dropped the promise of a minimum rate and kept intervening.

## Then and Now: Prague Gave Its Exit a Date

Two years later another central bank ended the same kind of floor. In November 2013 the Czech National Bank promised to keep the koruna weaker than 27 per euro, so that a euro would cost at least 27 koruna. The floor needed no support until the summer of 2015 and a great deal of it after that: "By March 2017, the interventions had totalled EUR 75 billion."[^cnb] Its exit went very differently:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2022-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# koruna per euro from the two dollar rates
koruna_per_euro = (rates["Czech Republic"] / rates["Euro Area"]).dropna()

# the change of the koruna's value in euros on the first day and the last day of the floor
euros_per_koruna = 1 / koruna_per_euro
change = euros_per_koruna.pct_change()
first_day, exit_day = change.loc["2013-11-07"], change.loc["2017-04-06"]
to_end_2017 = euros_per_koruna.loc["2017-12-29"] / euros_per_koruna.loc["2017-04-05"] - 1

koruna_per_euro = koruna_per_euro.loc["2013-01-02":"2017-12-29"]

# total reserves including gold, from millions of dollars to dollars
reserves = economics.get_foreign_exchange_reserves(countries="Czech Republic")["Czech Republic"] * 1_000_000
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["2012":"2018"]
```
{% endcapture %}
{% include ft-chart.html id="chf-then-now" src="/assets/data/article-charts.json" label="Czech koruna per euro from 2013 to 2017 and the foreign exchange reserves of the Czech Republic from 2012 to 2018" code=code_then_now mcp="What was the daily exchange rate of the Czech koruna and of the euro against the US dollar in the BIS data from 2 January 2013 to 29 December 2017, how many koruna did one euro cost on each day, and what were the total reserves of the Czech Republic at the end of each year from 2012 to 2018 according to the World Bank?" %}

**When the Czech floor ended in April 2017, the koruna rose by about one percent on the day.**

The Czech bank had told the market what to expect. It used what it calls a "hard commitment", a date before which the floor would not end, and moved that date several times. When the last one had passed, an exit was the expected next step, and the koruna rose slowly over the rest of the year. The Swiss bank had no such date, and I don't see how it could have had one, since the Czech interventions also "grew in size as the exit neared".[^cnb] The koruna was a smaller target as well, while the franc is bought in every crisis whatever the Swiss economy does. That is my reading of two cases, and two cases can't settle it.

For a currency that a central bank holds down I would therefore watch three things. The first is the reserves in months of imports, which show what the promise has cost. The second is how the currency it is tied to moves against the dollar, because a floor against a falling currency drags the tied one down against other currencies too. The last is the volatility of the exchange rate from before the peg, which is a better guide to the size of the move on the day it ends than anything measured while it holds.

[^snb2011]: [Swiss National Bank, press release of 6 September 2011](https://www.snb.ch/en/publications/communication/press-releases/2011/pre_20110906){:target="_blank"}
[^snb2014]: [Swiss National Bank, press release of 18 December 2014](https://www.snb.ch/en/publications/communication/press-releases/2014/pre_20141218){:target="_blank"}
[^options]: [Mirkov, Pozdeev and Söderlind, SNB Working Paper 2016-10](https://www.snb.ch/en/publications/research/working-papers/2016/working_paper_2016_10){:target="_blank"}
[^snb2015]: [Swiss National Bank, press release of 15 January 2015](https://www.snb.ch/en/publications/communication/press-releases/2015/pre_20150115){:target="_blank"}
[^jordan]: [Thomas Jordan, speech of 24 April 2015](https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn){:target="_blank"}
[^snbloss]: [Swiss National Bank, annual result for 2015, 4 March 2016](https://www.snb.ch/en/publications/communication/press-releases/2016/pre_20160304){:target="_blank"}
[^cnb]: [Czech National Bank, a look back at the exchange rate commitment](https://www.cnb.cz/en/monetary-policy/inflation-reports/boxes-and-annexes-contained-in-inflation-reports/A-look-back-at-the-discontinued-exchange-rate-commitment){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1999 to 2022, and the exchange rates up to 31 December 2025 for the third tab of the first chart; the World Bank's figures for total reserves including gold and reserves in months of imports, 2008 to 2018; and the OECD's monthly consumer price index, long-term interest rate and share price index and its quarterly growth of real GDP for Switzerland, 2008 to 2022.

**How the series is built:** the BIS gives each currency against the US dollar, one figure per day. The policy rate is the middle of the Swiss National Bank's target range for the three-month Libor in francs until June 2019 and its policy rate after that. Reserves are levels at the end of the year in dollars. The 10-year yield and the share price index are monthly averages, and the share price index has no dividends in it.

**What I did to it:** I divided the franc's dollar rate by the euro's to get francs per euro, and did the same for the koruna. For the size of a move I took the daily percentage change of the value of a franc in euros and divided it by the standard deviation of the 252 daily changes before that day, and by the 5% value at risk of the same window. I rebased the dollar value of the euro and the franc to 8 May 2014, the euro's highest day of that year, and share prices to December 2014. Inflation is the consumer price index against the same month a year before. I converted reserves from millions of dollars to dollars.

**Limits:** the exchange rate is one figure per day, so it doesn't show how far the franc went within the day on 15 January 2015. The reserves are yearly and in dollars, which hides the purchases of December 2014 and January 2015 and mixes purchases with changes in exchange rates and the gold price. The central bank's loss, its purchases in francs and the Czech interventions come from the documents in the sources and not from the series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Nikola Mirkov, Igor Pozdeev and Paul Söderlind, "[Toward Removal of the Swiss Franc Cap: Market Expectations and Verbal Interventions](https://www.snb.ch/en/publications/research/working-papers/2016/working_paper_2016_10){:target="_blank"}" (SNB Working Paper 2016-10, 2016), on what option prices said before the exit. Francis Breedon, Louisa Chen, Angelo Ranaldo and Nicholas Vause, "[Judgement Day: algorithmic trading around the Swiss franc cap removal](https://ideas.repec.org/p/boe/boeewp/0711.html){:target="_blank"}" (Bank of England Staff Working Paper No 711, 2018), on how the market worked in the minutes after the announcement. Thomas Jordan, "[SNB monetary policy after the discontinuation of the minimum exchange rate](https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn){:target="_blank"}" (speech at the General Meeting of Shareholders, 24 April 2015), the bank's own account of the decision.

{% include ft-charts-script.html %}
