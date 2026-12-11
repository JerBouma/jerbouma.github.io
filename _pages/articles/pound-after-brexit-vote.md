---
title: "The Pound After the Brexit Vote: 7.8% in One Day"
seo_title: "Pound After the Brexit Vote: Sterling's 2016 Fall Explained"
date: 2029-12-04 15:00:00 +0100
last_modified_at: 2029-12-04
permalink: /articles/pound-after-brexit-vote
excerpt: "On 24 June 2016, the day after the United Kingdom voted to leave the European Union, the pound fell 7.8% against the dollar. It was the largest fall on one day since the pound was floated in 1972, and 13 times its daily volatility."
description: "The pound after the Brexit vote of 2016: a fall of 7.8% in one day and 18.9% in seven months, a FTSE 100 that rose in pounds, and inflation that went from 0.4% to 3.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The pound closed at its highest of the year on the day of the referendum. One night later it had its largest fall since it was floated, and the share index that most people watch went up."
key_points:
  - "A pound cost $1.4870 on 23 June 2016 and $1.3704 a day later, a fall of 7.8% and the largest on one day since the pound was floated on 23 June 1972."
  - "The move was 13.1 times the pound's daily volatility of the year before. The FTSE 100 was above its level of the vote after four trading days in pounds, and only on 5 May 2017 in dollars."
  - "Inflation went from 0.4% in June 2016 to 3.2% in November 2017, while imports stayed larger than exports, by 1.4% of GDP in 2015 and 1.2% in 2019. The pound did not return to $1.4870 on any day up to the end of 2022."
cover:
  image: /assets/images/articles/pound-after-brexit-vote/cover.jpg
  alt: "A hall with long rows of tables where dozens of people sort and count ballot papers at night, with observers standing along the sides."
  credit: "Counting the referendum votes in Borehamwood in the night of 23 to 24 June 2016, photo by Steve Bowbrick, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:At_the_Brexit_referendum_count_(27821251922).jpg"
  position: "50% 55%"
  creator: "Steve Bowbrick"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 23 June 2016, the day the United Kingdom [voted](https://www.gov.uk/government/topical-events/eu-referendum){:target="_blank"} on its membership of the European Union, a pound cost $1.4870, its highest of that year. A day later it cost $1.3704. The fall of 7.8% was larger than on any other day since the pound was floated in 1972.

What does a fall like that do to an economy that sets no exchange rate and defends none? The answer in the data is that the pound took the whole shock at once and kept it. It was 18.9% lower after seven months, share prices in pounds rose because the companies behind them earn dollars and euros, and consumer prices followed a year later, with inflation going from 0.4% to 3.2%. The trade balance, which a cheaper currency is supposed to improve, hardly changed. With a floating currency the price of the country changes in one night, and where that change ends up is worth knowing for anyone who holds assets in a currency other than their own. I follow the pound from 2015 to 2022 with the daily exchange rates of the Bank for International Settlements, the FTSE 100 and FTSE 250, consumer prices of the Office for National Statistics, the Bank of England's gilt yields and the trade figures of the Global Macro Database.

## The Pound Lost 7.8% in a Day and 18.9% in Seven Months

The pound had risen in the week before the vote and fell further in the months after it. Dollars per pound from 2015 to 2017, June and July 2016 in the second tab and the pound against the euro in the third:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2022-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# dollars per pound, and euros per pound from the two dollar rates
dollars_per_pound = (1 / rates["United Kingdom"]).dropna()
euros_per_pound = (rates["Euro Area"] / rates["United Kingdom"]).dropna()

# the fall on 24 June 2016, and to the lowest quote after the vote
on_24_june = dollars_per_pound.loc["2016-06-24"] / dollars_per_pound.loc["2016-06-23"] - 1
lowest_day = dollars_per_pound.loc["2016-06-24":"2017-12-29"].idxmin()
to_the_low = dollars_per_pound.loc[lowest_day] / dollars_per_pound.loc["2016-06-23"] - 1

# the highest quote from the vote to the end of 2022
highest_after = dollars_per_pound.loc["2016-06-24":"2022-12-30"].max()

three_years = dollars_per_pound.loc["2015-01-02":"2017-12-29"]
june_and_july = dollars_per_pound.loc["2016-06-01":"2016-07-29"]
against_the_euro = euros_per_pound.loc["2015-01-02":"2017-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="bx-pound" src="/assets/data/article-charts.json" label="US dollars per pound from 2015 to 2017 and in June and July 2016, and euros per pound from 2015 to 2017" code=code_pound mcp="What was the daily exchange rate of the pound sterling against the US dollar in the BIS data from 2 January 2015 to 29 December 2017, how many dollars did one pound buy on 23 and 24 June 2016, and on which day in that period was the pound lowest?" %}

The vote was held on Thursday 23 June and the result came in during the night, so the quote of 24 June is the first that holds it. The pound had gained 5.2% in the five trading days before, from $1.4138 on 16 June, which fits a market that expected the country to stay. I can't show that expectation with an exchange rate alone, but the direction of the week is clear enough.

**A pound cost $1.4870 on 23 June 2016 and $1.3704 on 24 June, which is 7.8% less.** The next trading day took another 3.8%, and at $1.3187 on 27 June the pound was lower than on any day since 12 September 1985.

The fall went on for months. The low came 146 trading days after the vote, at $1.2066 on 16 January 2017, 18.9% below the rate of the referendum day. One of the steps on the way was 7 October 2016, when the pound dropped within minutes [during early Asian trading hours](https://www.bis.org/publ/mktc09.htm){:target="_blank"} and the daily quote ended 2.6% lower. Against the euro the pattern is the same with smaller numbers: 5.1% on the first day and 17.6% at the low of 29 August 2017.

A peg that breaks, as in [Mexico's peso crisis of 1994](/articles/tequila-crisis-1994), moves a currency to a level that had been building up behind the peg for years. The pound had no such backlog. It was a floating currency that was repriced for one piece of news, and the new price held: on no day up to the end of 2022 did a pound cost $1.4870 again. The closest it came was $1.4323 on 17 April 2018.

## A Move of 13 Times the Pound's Daily Volatility

A fall of 7.8% says how far the pound moved. How unusual that was for the pound is a different question, and the usual way to answer it is to divide the move by the volatility before it, here the standard deviation of the 252 daily changes up to the day before. The daily changes of the pound against the dollar from 2008 to 2017, and that volatility in the second tab:

{% capture code_move %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1953-01-01", end_date="2022-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

dollars_per_pound = (1 / rates["United Kingdom"]).dropna().to_frame("Dollars per pound")
dollars_per_pound.index = pd.to_datetime(dollars_per_pound.index)

# each daily change against the volatility of the 252 changes before it
econometrics = Econometrics(data=dollars_per_pound, rounding=6)

significance = econometrics.get_move_significance()
significance.columns = significance.columns.get_level_values(0)
significance.index = significance.index.astype(str)

on_24_june = significance.loc["2016-06-24"]
on_27_june = significance.loc["2016-06-27"]

# the volatility itself, and the largest falls and multiples of the whole series
change = significance["Return"]
volatility = change.rolling(252).std().shift(1)
largest_falls = change.nsmallest(5)
largest_multiples = significance["Volatility Multiple"].abs().nlargest(6)

# the year before the vote: the largest fall and the days with a move above 1%
year_before = change.loc[:"2016-06-23"].tail(252)
largest_fall_before = year_before.min()
days_above_1_percent = (year_before.abs() > 0.01).sum()

daily_changes = change.loc["2008-01-02":"2017-12-29"]
daily_volatility = volatility.loc["2008-01-02":"2017-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="bx-move" src="/assets/data/article-charts.json" label="Daily change of the pound against the US dollar from 2008 to 2017, and the volatility of the 252 daily changes before each day" code=code_move mcp="How unusual was the one-day move of the dollar value of the pound sterling on 24 June 2016, taking the reciprocal of the BIS daily rate of pounds per US dollar since 1953, measured in units of the volatility of the 252 daily changes before it, and when was the last fall on one day that was at least as large?" %}

**The pound's fall of 24 June 2016 was 13.1 times its daily volatility of the year before.** That volatility was 0.60% a day, which is not low for the pound.

The date of the referendum had been known since February, and on 24 of the 252 days before it the pound had already moved more than 1%. The largest fall among them was 1.6%.

Compared with the whole series, which starts in August 1953, only one day was worse. On 20 November 1967 the pound fell 12.8%, and that was a devaluation decided by the government under the fixed rates of the time. Since the pound was [floated](https://api.parliament.uk/historic-hansard/lords/1972/jun/23/sterling-floating-pound-decision){:target="_blank"} on 23 June 1972, 44 years to the day before the referendum, no fall on one day came close. The next largest is 5.2% on 2 November 1978, and the day after the pound left the European Exchange Rate Mechanism in 1992 comes to 4.5%.

Measured as a multiple the day ranks a little lower. Five days in the series have a higher multiple than 13.1, and all five fall between the devaluation of 1967 and the day of the float in 1972, when a fixed rate kept the measured volatility close to zero and made any move look enormous. In June 2016 the pound floated freely, the market knew the date, and the move was 13 times the volatility anyway. A value at risk built on the same 252 days puts it at 7.9 times the loss of a bad day.

A risk model has little to work with in a case like this. A known event with two outcomes does not show up in a volatility measured over the days before it, because on those days the outcome is not known yet.

## The FTSE 100 Rose in Pounds and Fell in Dollars

The share index that made the evening news recovered within a week. The FTSE 100 in pounds and in dollars with the day of the vote at 100, and the FTSE 250 in the second tab:

{% capture code_ftse %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^FTSE", "^FTMC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2017-12-31", benchmark_ticker=None, convert_currency=False)

# the FTSE 100 and the FTSE 250 at the close, in pounds
close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)

economics = Economics(start_date="1953-01-01", end_date="2022-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
dollars_per_pound = (1 / rates["United Kingdom"]).dropna()

# each index in pounds and converted to dollars at the rate of the day
shares = pd.DataFrame({"FTSE 100": close["^FTSE"], "FTSE 250": close["^FTMC"], "Dollars per pound": dollars_per_pound}).dropna()
shares["FTSE 100 in dollars"] = shares["FTSE 100"] * shares["Dollars per pound"]
shares["FTSE 250 in dollars"] = shares["FTSE 250"] * shares["Dollars per pound"]

# everything with 23 June 2016 at 100
indexed = shares / shares.loc["2016-06-23"] * 100
indexed = indexed.loc["2016-01-04":"2017-12-29"]

# the first close at or above the level of the vote
after = indexed.loc["2016-06-24":]
back_in_pounds = after[after["FTSE 100"] >= 100].index[0]
back_in_dollars = after[after["FTSE 100 in dollars"] >= 100].index[0]
```
{% endcapture %}
{% include ft-chart.html id="bx-ftse" src="/assets/data/article-charts.json" label="FTSE 100 and FTSE 250 in pounds and in US dollars from January 2016 to December 2017, 23 June 2016 = 100" code=code_ftse mcp="What were the daily closing levels of the FTSE 100 (^FTSE) and the FTSE 250 (^FTMC) from 4 January 2016 to 29 December 2017, by how much did each change between 23 June and 27 June 2016, and on which day did each first close above its level of 23 June 2016 again?" %}

**The FTSE 100 closed above its level of the vote again on 29 June 2016, four trading days later, and ended the year 12.7% higher.** On 28 December 2016 it passed its previous record close of 7,103.98, set on 27 April 2015.

A holder outside the United Kingdom saw something else. The return of a foreign holder is the return in pounds multiplied by the change of the pound. At the end of 2016 the index stood at 112.7 with the day of the vote at 100 and the pound at 82.8, which makes 93.3 in dollars. An unhedged dollar investor was 16.3% down on 27 June 2016 and had to wait until 5 May 2017 to see the level of the vote again.

The rise in pounds came from the same source as the fall in dollars. The companies in the FTSE 100 earn a large part of their revenue outside the United Kingdom, and a dollar of profit was worth more pounds after the vote than before it. The FTSE 250, with companies that sell more at home, shows what the vote did to British business as the market saw it. It fell 13.6% in two days in pounds, 23.4% in dollars, and took until 5 August 2016 to recover in pounds. That is my reading of the gap between the two indices. The data shows that they parted on the day, and it cannot show why.

## Inflation Went From 0.4% to 3.2%

A weaker pound makes everything bought abroad dearer, and that takes time to reach the shops. Consumer price inflation from 2015 to 2019, and Bank Rate with the 10-year gilt yield in the second tab:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2022-12-31")

# consumer prices against the same month a year before
prices = economics.get_consumer_price_index(countries="United Kingdom")["United Kingdom"].dropna()
prices.index = prices.index.astype(str)
inflation = prices.pct_change(12).loc["2015-01":"2019-12"]

# the price level over the two years after June 2016 and the two years before
two_years_after = prices.loc["2018-06"] / prices.loc["2016-06"] - 1
two_years_before = prices.loc["2016-06"] / prices.loc["2014-06"] - 1

# Bank Rate and the yield on 10-year gilts on each day
bank_rate = economics.get_central_bank_policy_rate(period="daily")["United Kingdom"].dropna()
bank_rate.index = bank_rate.index.astype(str)

gilt_yield = economics.get_long_term_interest_rate(countries="United Kingdom", period="daily")["United Kingdom"].dropna()
gilt_yield.index = gilt_yield.index.astype(str)

rates = pd.DataFrame({"10-year gilt yield": gilt_yield, "Bank Rate": bank_rate}).loc["2015-01-02":"2018-12-31"].dropna()

# the days on which Bank Rate changed
steps = bank_rate[bank_rate.diff() != 0].loc["2009-01-01":"2018-12-31"]

# the average price of a barrel of Brent crude in dollars in two months
commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)
brent = commodities["Crude oil Brent"].loc[["2016-06", "2017-11"]]
```
{% endcapture %}
{% include ft-chart.html id="bx-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in the United Kingdom from 2015 to 2019, and Bank Rate and the 10-year gilt yield from 2015 to 2018" code=code_prices mcp="How did the consumer price index of the United Kingdom change on the same month a year before from January 2015 to December 2019, on which days between 2009 and 2018 did the Bank of England change its policy rate according to the BIS, and what was the daily 10-year government bond yield of the United Kingdom from 2 January 2015 to 31 December 2018?" %}

**Inflation was 0.4% in June 2016 and 3.2% in November 2017.** It was at or above the Bank of England's target of 2% in every month from February 2017 to December 2018, 23 months in a row. Over the two years after June 2016 consumer prices rose 5.2%, against 0.4% over the two years before.

The Bank of England saw it coming and chose to let it happen. On 4 August 2016 it [cut](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2016/mpc-august-2016){:target="_blank"} Bank Rate to 0.25% from 0.5%, the first change since March 2009, and expanded its purchases of government bonds by £60 billion. In the same statement it wrote that "the fall in sterling is likely to push up on CPI inflation in the near term" and called the choice "a trade-off for the MPC between delivering inflation at the target and stabilising activity around potential". Fifteen months later it [raised](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2017/november-2017){:target="_blank"} the rate back to 0.5% and described the overshoot as one that "predominantly reflects the effects on import prices of the referendum-related fall in sterling".

The gilt market moved with the central bank. The 10-year yield was 1.48% on the day of the vote and 1.22% a day later, and on 12 August 2016 it stood at 0.61%, the lowest in the Bank of England's series from 1993 to 2018. Investors sold the currency and bought the government's bonds on the same day. My reading is that they expected a weaker economy and lower rates, and had no doubt that the government would pay.

Not all of the 3.2% is the pound. A barrel of Brent crude cost $48.5 on average in June 2016 and $62.6 in November 2017, which is 29% more in dollars before the exchange rate is counted. The Bank's "predominantly" is its own estimate of the split, and the series here can't check it.

## The Gap Between Exports and Imports Did Not Close

A cheaper currency should help exporters and make imports less attractive, so the trade balance is where a devaluation is supposed to pay off. Exports and imports as a share of GDP from 2010 to 2019, and the current account in the second tab:

{% capture code_trade %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2022-12-31")

# exports and imports of goods and services as a share of GDP
exports = economics.get_exports_to_gdp_ratio(countries="United Kingdom")["United Kingdom"]
imports = economics.get_imports_to_gdp_ratio(countries="United Kingdom")["United Kingdom"]

# the current account balance as a share of GDP
current_account = economics.get_current_account_balance_to_gdp_ratio(countries="United Kingdom")["United Kingdom"]

trade = pd.DataFrame({"Exports": exports, "Imports": imports, "Current account": current_account})
trade.index = trade.index.astype(str)
trade = trade.loc["2010":"2019"]

# exports minus imports
trade["Gap"] = trade["Exports"] - trade["Imports"]
```
{% endcapture %}
{% include ft-chart.html id="bx-trade" src="/assets/data/article-charts.json" label="Exports and imports of goods and services of the United Kingdom as a share of GDP from 2010 to 2019, and the current account balance as a share of GDP" code=code_trade mcp="What were the exports to GDP ratio, the imports to GDP ratio and the current account balance to GDP ratio of the United Kingdom in each year from 2010 to 2019 according to the Global Macro Database, and how did the gap between exports and imports change between 2015 and 2019?" %}

**Imports were 1.4% of GDP larger than exports in 2015 and 1.2% larger in 2019.** In between, exports went to 31.0% of GDP in 2017 from 27.9% in 2015, a rise of 3.1 percentage points. Imports rose 3.0 points over the same two years.

Both lines went up together because both are measured in pounds. Goods priced in dollars or euros cost more pounds after the vote whether they were sold or bought, so the shares rose without much change in what crossed the border. My reading is that the exchange rate changed the prices of trade more than the quantities in these years, although shares in current prices can't separate the two.

The current account did improve, to a deficit of 3.4% of GDP in 2017 from 4.8% in 2015. Most of that is the same effect that lifted the FTSE 100. British investors earn income on assets abroad in foreign currency, and that income was worth more in pounds while the payments to foreign holders of British assets were not.

## Then and Now: In 2022 the Pound Fell and Gilt Yields Rose

Six years later the pound had another fall that began with a political decision, and that time the bond market went the other way. The pound in the 67 trading days after 23 June 2016 and after 22 September 2022, and the change of the 10-year gilt yield in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2022-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
dollars_per_pound = (1 / rates["United Kingdom"]).dropna()

gilt_yield = economics.get_long_term_interest_rate(countries="United Kingdom", period="daily")["United Kingdom"].dropna()
gilt_yield.index = gilt_yield.index.astype(str)

# the 67 trading days after the last quote before each fall
number_of_days = 67
pound_after, yield_after = {}, {}
for last_quote in ["2016-06-23", "2022-09-22"]:
    start = dollars_per_pound.index.get_loc(last_quote)
    window = dollars_per_pound.iloc[start : start + number_of_days + 1]
    pound_after[last_quote] = (window / window.iloc[0] * 100).reset_index(drop=True)

    start = gilt_yield.index.get_loc(last_quote)
    window = gilt_yield.iloc[start : start + number_of_days + 1]
    yield_after[last_quote] = (window - window.iloc[0]).reset_index(drop=True)

pound_after = pd.DataFrame(pound_after)
yield_after = pd.DataFrame(yield_after)

# the first day on which the pound was back at its level of 22 September 2022
after_2022 = dollars_per_pound.loc["2022-09-23":]
back = after_2022[after_2022 >= dollars_per_pound.loc["2022-09-22"]].index[0]
```
{% endcapture %}
{% include ft-chart.html id="bx-then-now" src="/assets/data/article-charts.json" label="US dollars per pound and the change of the 10-year gilt yield in the 67 trading days after 23 June 2016 and after 22 September 2022" code=code_then_now mcp="How many US dollars did one pound buy on each day from 22 September 2022 to 30 December 2022 in the BIS daily exchange rates, what was the daily 10-year government bond yield of the United Kingdom over the same days, and on which days were the pound lowest and the yield highest?" %}

On 23 September 2022 the Chancellor of the Exchequer [presented](https://www.gov.uk/government/publications/the-growth-plan-2022-documents){:target="_blank"} a plan of tax cuts paid for with borrowing. The pound fell 2.4% that day and 2.4% the next, and at $1.0597 on 28 September it was 6.5% below its level of 22 September and lower than on any day since 6 March 1985. Each of the two days was about 4.4 times the pound's daily volatility, a third of the multiple of 2016.

**The 10-year gilt yield rose 1.02 percentage points in 12 trading days, to 4.65% on 10 October 2022 from 3.63%, where in 2016 it had fallen 0.26 points on the first day.** A currency and a bond market that fall together mean that investors want to be paid more for holding the country's debt. The Bank of England [started](https://www.bankofengland.co.uk/news/2022/september/bank-of-england-announces-gilt-market-operation){:target="_blank"} "temporary purchases of long-dated UK government bonds" on 28 September.

The other difference is how it ended. The pound was back above its level of 22 September after eight trading days, and on 17 October a new Chancellor [announced](https://www.gov.uk/government/speeches/chancellor-statement-17-october){:target="_blank"} that he would "reverse almost all the tax measures announced in the Growth Plan three weeks ago". On 30 December 2022 a pound cost $1.2026, 6.2% more than before the plan. After 67 trading days in 2016 it was 13.0% below the rate of the vote. The plan of 2022 could be withdrawn, and it was. The result of 2016 could not, and the pound stayed down.

For a fall of a floating currency I would therefore look at the bond yield of the same day before anything else. Falling yields point to a shock to growth that the central bank can lean against, as in 2016. Rising yields point to doubt about the government's finances, which is the dangerous kind. After that come the share of company earnings made abroad, which decides whether the share index in local currency says anything about the economy, and import prices, which carry the fall into inflation about a year later.


### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, August 1953 to December 2022; the Bank of England's daily 10-year nominal par yield of gilts, 2015 to 2022; the consumer price index of the Office for National Statistics, 2014 to 2019; the World Bank's monthly price of Brent crude for June 2016 and November 2017; exports, imports and the current account as a share of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, 2010 to 2019; and the closing levels of the FTSE 100 and FTSE 250, 2015 to 2017.

**How the series is built:** the BIS gives each currency against the US dollar, one figure per day. The share indices are price indices in pounds without dividends. Exports, imports and GDP are in pounds at the prices of each year. The consumer price index is published to one decimal, so an inflation rate computed from it can differ by 0.1 percentage point from the rate the statistics office publishes.

**What I did to it:** I took the inverse of the BIS rate to get dollars per pound and divided the euro's dollar rate by the pound's to get euros per pound. For the size of a move I took the daily percentage change of the dollar value of a pound and divided it by the standard deviation of the 252 daily changes before that day, and by the 5% value at risk of the same window. I multiplied each share index by the dollar rate of the same day and set all four lines to 100 on 23 June 2016, leaving out the days on which either London or the exchange rate has no quote. Inflation is the index against the same month a year before. The gap in trade is exports minus imports, both as a share of GDP. For the comparison with 2022 I counted trading days from the last quote before each fall and took the gilt yield as its change since that day.

**Limits:** the exchange rate is one figure per day, so the moves within the night of the count and within 7 October 2016 are not in it. The share indices leave out dividends, which understates the return in both currencies by the same amount. Yearly trade shares in current prices cannot separate prices from volumes, and nothing in these series separates the effect of the pound on inflation from that of the oil price. The decisions and quotes of the Bank of England and the Treasury come from the documents linked in the text and not from the series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kristin Forbes, Ida Hjortsoe and Tsvetelina Nenova, "[The shocks matter: improving our estimates of exchange rate pass-through](https://www.bankofengland.co.uk/external-mpc-discussion-paper/2015/the-shocks-matter-improving-our-estimates-of-exchange-rate-pass-through){:target="_blank"}" (Bank of England External MPC Unit Discussion Paper No. 43, 2015), on why the effect of the pound on prices depends on what moved it. Benjamin Born, Gernot Müller, Moritz Schularick and Petr Sedláček, "[The Costs of Economic Nationalism: Evidence from the Brexit Experiment](https://academic.oup.com/ej/article/129/623/2722/5506774){:target="_blank"}" (The Economic Journal, 2019), an estimate of what the vote cost in output by the end of 2018. Markets Committee, "[The sterling 'flash event' of 7 October 2016](https://www.bis.org/publ/mktc09.htm){:target="_blank"}" (Bank for International Settlements, Markets Committee Papers No. 9, 2017), on the fall within minutes that a daily series does not show.

{% include ft-charts-script.html %}
