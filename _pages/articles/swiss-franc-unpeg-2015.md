---
title: "The Swiss Franc's 2015 Unpegging: 16.8% in One Day"
seo_title: "Swiss Franc 2015 Unpeg: Why the SNB Dropped the Euro Floor"
date: 2028-01-11 15:00:00 +0100
last_modified_at: 2026-12-10
permalink: /articles/swiss-franc-unpeg-2015
excerpt: "On 15 January 2015 the Swiss National Bank dropped its minimum rate of 1.20 francs per euro, and the franc gained 16.8% against the euro that day. The move was 158 times the franc's daily volatility of the year before."
description: "The Swiss franc unpeg of 2015 explained: the SNB ended its floor of 1.20 per euro, the franc rose 16.8% in a day, and the policy rate went to -0.75% for seven years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For more than three years the Swiss National Bank promised to buy euros without limit to keep the franc weak. Four weeks after repeating the promise it stopped, without warning."
key_points:
  - "A euro cost 1.2010 francs on 14 January 2015 and 1.0280 a day later, so the franc gained 16.8% against the euro in one day, more than in any of the 4,105 trading days before."
  - "The move was 158 times the franc's daily volatility of the year before, and 20 times the volatility of the last day before the floor, because the floor itself had made the franc look calm."
  - "The floor had taken reserves to $546 billion from $331 billion. After it the policy rate stayed at -0.75% until June 2022 and the central bank booked a loss of 23.3 billion francs over 2015."
cover:
  image: /assets/images/articles/swiss-franc-unpeg-2015/cover.jpg
  alt: "The pale stone front of the Swiss National Bank in Bern, with a curved gable, tall windows and two trees on the square in front of it under a blue sky."
  credit: "Swiss National Bank in Bern, photo by Robbie Conceptuel, 30 September 2024, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Schweizerische_Nationalbank_Swiss_National_Bank_in_Bern_by_Robbie_Conceptuel.png"
  position: "50% 45%"
  creator: "Robbie Conceptuel"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 14 January 2015 a euro cost 1.2010 Swiss francs, a fraction above the minimum of 1.20 that the Swiss National Bank had defended since 6 September 2011. The next morning the bank ended the minimum, and by the daily fixing a euro cost 1.0280 francs. The franc had gained 16.8% against the euro in one day.

Why did a central bank that can print its own currency without limit give up a floor under a foreign one? The bank could always create more francs. What stopped it was the cost of doing so: reserves had gone to $546 billion from $331 billion in three years, and the euro was falling against the dollar and taking the franc with it. A promise to keep a currency weak has no natural end, so the end comes when the central bank decides the balance sheet is large enough, and announcing that date in advance invites more buying. I follow the episode from 2011 to 2022 with the daily exchange rates and policy rates of the Bank for International Settlements, the World Bank's reserve figures and the OECD's series for prices, output, bond yields and share prices.

## The Floor Held for 1,227 Days and Ended in One

The floor started as abruptly as it ended. Francs per euro from 2011 to 2016, and January 2015 in the second tab:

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
```
{% endcapture %}
{% include ft-chart.html id="chf-floor" src="/assets/data/article-charts.json" label="Swiss francs per euro from 2011 to 2016, and in January 2015" code=code_floor mcp="What was the daily exchange rate of the Swiss franc and of the euro against the US dollar in the BIS data from 3 January 2011 to 30 December 2016, and how many Swiss francs did one euro cost on each day when the first is divided by the second?" %}

In October 2007 a euro had cost 1.68 francs. During the euro area's debt crisis money moved into the franc, and on 10 August 2011 the price was 1.0451. On 6 September the Swiss National Bank [announced](https://www.snb.ch/en/publications/communication/press-releases/2011/pre_20110906){:target="_blank"} that it would "no longer tolerate a EUR/CHF exchange rate below the minimum rate of CHF 1.20" and that it was "prepared to buy foreign currency in unlimited quantities". The euro went from 1.1112 to 1.2036 francs that day.

For the next 1,227 days the rate stayed between 1.2007 and 1.2599. A floor that keeps a currency weak is the mirror image of the peg that failed in [Mexico's peso crisis of 1994](/articles/tequila-crisis-1994). Mexico defended a strong peso with dollars it could run out of. Switzerland defended a weak franc with francs, which it creates itself.

**On 15 January 2015 the franc went from 83.26 to 97.28 euro cents, a gain of 16.8% in one day.** It did not stop there. On 23 January a euro cost 0.9816 francs, less than one franc, and the franc was 22.3% above its level under the floor.

At the end of 2015 the price was 1.0835 and the gain 10.8%. The rate did not return to 1.20 in any year up to 2022. The closest it came was 1.1986 on 25 April 2018.

## A Move of 158 Times the Franc's Daily Volatility

A gain of 16.8% says how far the franc moved. How unusual that was for the franc is a separate question, and the usual answer is to divide the move by the volatility before it, here the standard deviation of the 252 daily changes up to the day before. The daily changes of the franc against the euro, and that volatility in the second tab:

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

**The franc's move of 15 January 2015 was 158 times its daily volatility.** It was also larger than every one of the 4,105 daily changes since the euro began in 1999. The largest rise before it was 3.3%, on 11 July 2011.

The 158 comes mostly from the floor. With the minimum in place the franc barely moved, and its volatility over the year before was 0.106% a day. The largest change in those 252 days was 0.5%. A risk model with a one-year window had seen nothing else, and a value at risk built on it put the 16.8% at 113 times the loss of a bad day.

Against the volatility of 5 September 2011, the last day before the floor, the same move is 20 times the daily figure of 0.853%. That is a large move by any standard, and the first day of the floor, when the franc lost 7.7%, was nine times the volatility of its own time. The dollar gives a third reading. The franc was never tied to it, so its dollar rate kept moving under the floor, and the gain of 16.2% against the dollar on 15 January was 39 times the volatility of that rate.

A peg lowers the volatility you measure, and the risk of the day it ends is not in that number.

Markets were not positioned for it. Nikola Mirkov, Igor Pozdeev and Paul Söderlind [studied](https://www.snb.ch/en/publications/research/working-papers/2016/working_paper_2016_10){:target="_blank"} options on the exchange rate and conclude that "the markets did not anticipate the discontinuation of the policy". Urban Jermann [derives](https://ideas.repec.org/p/nbr/nberwo/21977.html){:target="_blank"} from option prices that the chance of the floor surviving another three months, as the market saw it, had reached 95% in August 2014.

## Reserves Went to $546 Billion From $331 Billion Under the Floor

The cost of the floor is on the central bank's balance sheet. Every euro bought to keep the rate above 1.20 was paid for with new francs and added to the reserves. Switzerland's reserves in dollars, in months of imports, and the euro and the franc against the dollar in the third tab:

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

**Reserves were $330.6 billion at the end of 2011 and $545.8 billion at the end of 2014.** Most of the rise came in 2012, when they went up by $201 billion.

Set against trade the jump is as clear. The reserves covered 7.4 months of imports at the end of 2011 and 12.3 months a year later. In 2013 and 2014 they hardly changed.

That changed at the end of 2014. The euro had cost $1.3953 on 8 May 2014 and cost $1.1774 on 14 January 2015, 15.6% less, and the European Central Bank was a week away from [announcing](https://www.ecb.europa.eu/press/pr/date/2015/html/pr150122_1.en.html){:target="_blank"} bond purchases of €60 billion a month. A franc tied to the euro fell with it and lost 14.4% against the dollar in the same months. The Swiss National Bank named this in its [statement of 15 January](https://www.snb.ch/en/publications/communication/press-releases/2015/pre_20150115){:target="_blank"}: "The euro has depreciated considerably against the US dollar and this, in turn, has caused the Swiss franc to weaken against the US dollar."

Its chairman, Thomas Jordan, gave the other half of the reason [three months later](https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn){:target="_blank"}. The minimum rate "could only be enforced through permanent currency interventions of rapidly increasing magnitude". The yearly reserve figures can't show those weeks. My reading is that the bank weighed a loss on the reserves it had against a larger loss on the reserves it would have had after another year of buying, and the data shows the size of the first and not of the second.

## The Policy Rate Stayed at -0.75% for More Than Seven Years

With the floor gone, the bank used the one instrument it had left to make francs less attractive. The policy rate from 2008 to 2022, and the yield on 10-year government bonds in the second tab:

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

The first step below zero came four weeks before the exit. On 18 December 2014 the bank [announced](https://www.snb.ch/en/publications/communication/press-releases/2014/pre_20141218){:target="_blank"} a rate of -0.25% on the deposits that banks hold with it, to apply from 22 January, and in the same statement said it would continue to enforce the minimum rate "with the utmost determination". On 15 January it lowered that rate to -0.75% before it had been charged for a single day.

**The policy rate stayed at -0.75% from 15 January 2015 to 16 June 2022, which is 2,710 days.** It rose to -0.25% the next day and was above zero again on 23 September 2022.

The bond market followed. The 10-year yield averaged 0.38% in December 2014 and -0.07% in January 2015, and it was below zero in 71 of the 84 months from 2015 to 2021, with a low of -0.98% in August 2019. For a pension fund or insurer with liabilities in francs this was the lasting effect of the day. The jump in the currency took a day, and the discount rate stayed below zero for most of seven years.

## Prices Fell for 20 Months and the Central Bank Lost 23.3 Billion Francs

A stronger franc makes imports cheaper and exports dearer, so the first place to look for the damage is prices and output. Consumer prices, quarterly output and share prices:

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

**Consumer prices were lower than a year before in every month from December 2014 to July 2016, 20 months in a row.** The largest fall was 1.5%, in January 2016. For a central bank that had introduced the floor in 2011 against "the risk of a deflationary development", this was the outcome it had spent three years preventing, in a mild form.

Output shrank 0.3% in the first quarter of 2015, after quarters of 0.6% to 0.9% growth in 2014, and grew 0.2% and 0.7% in the two quarters after. There was no recession. The monthly share price index stood at 95.5 in January 2015 with December 2014 at 100 and was back at 102.0 in March, although a monthly average hides most of what happened on the day itself.

The clearest loss was the central bank's own. Its reserves are in euros, dollars and other currencies and its accounts are in francs, so a stronger franc lowers their value at once. The bank [reported](https://www.snb.ch/en/publications/communication/press-releases/2016/pre_20160304){:target="_blank"} a loss of 23.3 billion francs for 2015, after a profit of 38.3 billion for 2014, with exchange rate losses of 26.4 billion. The same accounts suggest that the buying did not end with the floor. Foreign currency investments were 593 billion francs at the end of 2015, against 510 billion a year before, and on 15 January the bank had said it would "remain active in the foreign exchange market". It dropped the promise of a fixed rate and kept the interventions.

## Then and Now: The Koruna's Floor Ended With a 1.2% Move

Two years later another central bank ended the same kind of floor, and its currency moved 1.2% on the day. Czech koruna per euro from 2013 to 2017, and the Czech reserves in the second tab:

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

The Czech National Bank set a floor of 27 koruna per euro on 7 November 2013, and the koruna lost 4.0% that day. The bank [describes](https://www.cnb.cz/en/monetary-policy/inflation-reports/boxes-and-annexes-contained-in-inflation-reports/A-look-back-at-the-discontinued-exchange-rate-commitment){:target="_blank"} how the floor needed no support until the summer of 2015 and a great deal after it: "By March 2017, the interventions had totalled EUR 75 billion." Czech reserves were $56.2 billion at the end of 2013 and $148.0 billion at the end of 2017.

**On 6 April 2017 the floor ended, and a euro went from 27.06 to 26.73 koruna, a gain of 1.2% for the koruna against 16.8% for the franc.** By 29 December 2017 a euro cost 25.54 koruna and the gain was 6.0%, spread over nine months.

The Czech bank had told the market what to expect. It used what it calls a "hard commitment", a date before which the floor would not end, and moved that date several times. When the last one had passed, an exit was the expected next step. The Swiss bank had no such date, and I don't see how it could have had one. A floor defended with unlimited purchases invites more buying the closer its announced end comes, and the Czech interventions that "grew in size as the exit neared" show that this happened in Prague as well. The koruna was also a smaller target than the franc, which investors buy in a crisis whatever the Swiss economy does. That comparison is my reading of two cases, and two cases can't settle it.

The volatility measure fails in the same way in both. The koruna's 1.2% was 38 times its daily volatility of the year before, because the floor had left almost no volatility to measure.

For a currency that a central bank holds down I would therefore watch three things. The first is the reserves in months of imports, which show what the promise has cost. The second is the anchor currency against the dollar, because a floor against a falling currency weakens the pegged one against everything else. The last is the volatility of the exchange rate from before the peg, which is a better guide to the size of the move on the day it ends than anything measured while it holds.


### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1999 to 2022; the World Bank's figures for total reserves including gold and reserves in months of imports, 2008 to 2018; and the OECD's monthly consumer price index, long-term interest rate and share price index and its quarterly growth of real GDP for Switzerland, 2008 to 2022.

**How the series is built:** the BIS gives each currency against the US dollar, one figure per day. The policy rate is the middle of the Swiss National Bank's target range for the three-month Libor in francs until June 2019 and its policy rate after that. Reserves are levels at the end of the year in dollars. The 10-year yield and the share price index are monthly averages, and the share price index has no dividends in it.

**What I did to it:** I divided the franc's dollar rate by the euro's to get francs per euro, and did the same for the koruna. For the size of a move I took the daily percentage change of the value of a franc in euros and divided it by the standard deviation of the 252 daily changes before that day, and by the 5% value at risk of the same window. I rebased the dollar value of the euro and the franc to 8 May 2014, the euro's highest day of that year, and share prices to December 2014. Inflation is the consumer price index against the same month a year before. I converted reserves from millions of dollars to dollars.

**Limits:** the exchange rate is one figure per day, so it doesn't show how far the franc went within the day on 15 January 2015. The reserves are yearly and in dollars, which hides the purchases of December 2014 and January 2015 and mixes purchases with changes in exchange rates and the gold price. The central bank's loss, its purchases in francs and the Czech interventions come from the documents named in the text and not from the series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Nikola Mirkov, Igor Pozdeev and Paul Söderlind, "[Toward Removal of the Swiss Franc Cap: Market Expectations and Verbal Interventions](https://www.snb.ch/en/publications/research/working-papers/2016/working_paper_2016_10){:target="_blank"}" (SNB Working Paper 2016-10, 2016), on what option prices said before the exit. Francis Breedon, Louisa Chen, Angelo Ranaldo and Nicholas Vause, "[Judgement Day: algorithmic trading around the Swiss franc cap removal](https://ideas.repec.org/p/boe/boeewp/0711.html){:target="_blank"}" (Bank of England Staff Working Paper No 711, 2018), on how the market worked in the minutes after the announcement. Thomas Jordan, "[SNB monetary policy after the discontinuation of the minimum exchange rate](https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn){:target="_blank"}" (speech at the General Meeting of Shareholders, 24 April 2015), the bank's own account of the decision.

{% include ft-charts-script.html %}
