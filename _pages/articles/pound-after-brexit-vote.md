---
title: "The Pound After the Brexit Vote: 7.8% in One Day"
seo_title: "Pound After the Brexit Vote: Sterling's 2016 Fall Explained"
date: 2031-10-21 15:00:00 +0200
last_modified_at: 2029-12-04
permalink: /articles/pound-after-brexit-vote
excerpt: "The night the United Kingdom voted to leave the European Union, the pound had its worst day in decades. What came after says a lot about how a floating currency takes a shock."
description: "The pound after the Brexit vote of 2016: a fall of 7.8% in one day and 18.9% in seven months, a FTSE 100 that rose in pounds, and inflation that went from 0.4% to 3.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In June 2016 the United Kingdom voted on whether to stay in the European Union. The votes were counted through the night, and the pound was traded while they were."
cover:
  image: /assets/images/articles/pound-after-brexit-vote/cover.jpg
  alt: "A hall with long rows of tables where dozens of people sort and count ballot papers at night, with observers standing along the sides."
  credit: "Counting the referendum votes in Borehamwood in the night of 23 to 24 June 2016, photo by Steve Bowbrick, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:At_the_Brexit_referendum_count_(27821251922).jpg"
  position: "50% 55%"
  creator: "Steve Bowbrick"
  license: "https://creativecommons.org/licenses/by/2.0/"
---


On Thursday 23 June 2016 the United Kingdom voted on whether to stay in the European Union. The Prime Minister, David Cameron, had promised this referendum years before, and he campaigned for Remain. The pound had risen in the week before, which fits a market that expected the country to stay, and it closed that day at its highest of the year. After the polls closed the counting started in town halls and sports halls across the country. One of the first results came from Sunderland in the north east of England, and it showed a much larger vote to leave than had been expected.

By the morning Leave had won a narrow majority and Cameron said he would step down. What follows is what the pound did that night and in the years after it, who gained and who lost from it, and why a fall six years later, which looked much the same at first, ended so differently.

## The Pound Had Its Worst Day Since It Was Floated

Since 1972 the pound has floated, which means that no central bank defends a level for it and the market sets its price every day.[^float] So when the result came in, there was nothing to hold it up, and the pound took the news at once:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1953-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# dollars per pound, and euros per pound from the two dollar rates
dollars_per_pound = (1 / rates["United Kingdom"]).dropna()
euros_per_pound = (rates["Euro Area"] / rates["United Kingdom"]).dropna()

# the fall on 24 June 2016, and to the lowest quote after the vote
on_24_june = dollars_per_pound.loc["2016-06-24"] / dollars_per_pound.loc["2016-06-23"] - 1
lowest_day = dollars_per_pound.loc["2016-06-24":"2017-12-29"].idxmin()
to_the_low = dollars_per_pound.loc[lowest_day] / dollars_per_pound.loc["2016-06-23"] - 1

# the highest quote from the vote to the end of 2025, and the last quote of 2025
highest_after = dollars_per_pound.loc["2016-06-24":"2025-12-31"].max()
end_of_2025 = dollars_per_pound.loc["2025-12-31"]
since_the_vote = end_of_2025 / dollars_per_pound.loc["2016-06-23"] - 1

three_years = dollars_per_pound.loc["2015-01-02":"2017-12-29"]
to_2025 = dollars_per_pound.loc["2015-01-02":"2025-12-31"]
june_and_july = dollars_per_pound.loc["2016-06-01":"2016-07-29"]
against_the_euro = euros_per_pound.loc["2015-01-02":"2017-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="bx-pound" src="/assets/data/article-charts.json" label="US dollars per pound from 2015 to 2017, from 2015 to 2025 and in June and July 2016, and euros per pound from 2015 to 2017" code=code_pound mcp="What was the daily exchange rate of the pound sterling against the US dollar in the BIS data from 2 January 2015 to 31 December 2025, how many dollars did one pound buy on 23 and 24 June 2016 and on 31 December 2025, and on which day in that period was the pound lowest?" %}

**On the first day after the vote the pound lost close to 8% against the dollar.**

Nobody knew what would come in place of the membership, how long it would take to agree or what it would cost, and with that much doubt investors at home and abroad wanted to own fewer things priced in pounds. The fall went on through the summer and autumn, while the new government of Theresa May worked out what leaving would mean, and the pound reached its low in January 2017, almost a fifth below its level on the day of the referendum.

The pound never got back to where it was on the evening of the vote. The country formally left the European Union at the end of January 2020, the pound hit a lower point still in the autumn of 2022, and on 31 December 2025 a pound bought about $1.35, roughly a tenth less than on the day of the referendum.

## No Risk Model Could Have Seen It Coming

How unusual a move is depends on how much a currency normally moves in a day, which is called its volatility. Set against the pound's ordinary days, the morning after the vote stands out on its own:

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

**The fall was about 13 times the size of a normal daily move of the pound in the year before.**

The date of the vote had been known since February, and the pound had been nervous in the months before it, so this was not a quiet currency taken by surprise. In the whole series, which goes back to the 1950s, only one day was worse: November 1967, when the government of Harold Wilson devalued the pound under the fixed exchange rates of that time.

A risk model built on the year before had little to work with. A vote with two outcomes does not show up in the price moves of the days before it, because on those days nobody knows the outcome yet.

## London's Largest Companies Gained From a Weaker Pound

The share index that the evening news reports is the FTSE 100, the hundred largest companies listed in London, and the FTSE 250 holds the 250 companies after those. Whether the vote looked like a loss depended on which index you watched and in which currency you counted:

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

**Within a week the FTSE 100 was higher than on the day of the vote.**

That looked odd while the currency was falling, but many of the companies in the index are oil producers, miners, drug makers and banks that earn a large part of their money abroad. A dollar of profit was worth more pounds after the vote than before it. An investor outside the country who counted in dollars saw the same shares lose value, and had to wait until the spring of 2017 to see the level of the vote again.

The FTSE 250, whose companies sell more at home, fell harder and needed weeks to recover even in pounds. My reading is that the gap between the two shows what investors thought the vote meant for British business. The prices show that the two indices parted on the day, but they can't show why.

## Prices in the Shops Followed About a Year Later

A weaker pound makes everything bought from abroad dearer, from fuel to food, and it takes time for that to reach the shops. For British households that happened over the following year:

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

**Inflation went from almost nothing in the summer of the vote to above 3% by the end of 2017.**

The Bank of England saw it coming and chose to accept it. In August 2016 it cut its interest rate for the first time since 2009 and bought more government bonds, while writing that "the fall in sterling is likely to push up on CPI inflation in the near term", CPI being the consumer price index.[^aug] It called this a trade-off between keeping inflation at its target of 2% and supporting jobs and growth, and it chose growth. When it raised the rate again in November 2017, it said the overshoot, the part of inflation above that target, "predominantly reflects the effects on import prices of the referendum-related fall in sterling".[^nov] Oil had also become dearer in those months, so "predominantly" is the Bank's own judgement of how much the pound mattered, which these figures can't check.

Gilts are the bonds with which the British government borrows, and here investors did the opposite of what they did with the currency. They sold pounds but bought gilts. A higher price for a bond means a lower yield, the interest an investor earns by buying it, and in August the yield on 10-year gilts fell to the lowest in the Bank of England's series. My reading is that investors expected a weaker economy and lower rates, and had no doubt that the government would pay them back.

## Trade With the World Hardly Changed

A cheaper currency should help exporters and make imports less attractive, so trade is where a fall like this is supposed to pay off. Measured against GDP, the size of the economy, both sides of the trade account moved after the vote:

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

**The country kept buying more from abroad than it sold, by about as much as before the vote.**

Exports and imports both rose as a share of the economy, and they rose together. Both are measured in pounds, and goods priced in dollars or euros cost more pounds after the vote whether they were sold or bought. My reading is that the pound changed the prices of trade more than the amounts that crossed the border, although figures in current prices can't separate the two.

The current account, which adds the income on investments abroad to trade, did improve. That is the same effect that lifted the FTSE 100: British investors earn income abroad in foreign currency, and it was worth more in pounds.

## Then and Now: In 2022 the Pound Fell and Gilt Yields Rose

Six years later the pound had another sharp fall after a political decision. On 23 September 2022 the Chancellor of the Exchequer, Kwasi Kwarteng, presented a plan of large tax cuts paid for with borrowing, at a time when prices were already rising fast.[^growth] The pound fell again, though by less than after the vote:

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

**This time investors doubted the government itself, and it backed down within weeks.**

In 2022 investors sold the pound and the gilts together, and the 10-year yield rose by about a percentage point in less than three weeks. A rising yield means that bond prices are falling. When a country's currency and its bonds fall together, investors want to be paid more for lending to its government, and that is the more dangerous kind of fall. Within a week the Bank of England started "temporary purchases of long-dated UK government bonds".[^gilt] The pound was back at its level from before the plan within two weeks, and less than a month after the plan a new Chancellor said he would "reverse almost all the tax measures announced in the Growth Plan".[^reverse] A plan could be withdrawn, and it was. The result of a referendum could not, and the pound stayed down.

When a floating currency falls, I would therefore look first at what the government's bond yields do on the same day. Falling yields point to a blow to growth that the central bank can soften, as in 2016. Rising yields point to doubt about the government's finances. After that, the share of company profits earned abroad decides whether the share index says anything about the economy at home, and import prices carry the fall into the shops about a year later.


[^float]: [House of Lords, statement on floating the pound, 23 June 1972](https://api.parliament.uk/historic-hansard/lords/1972/jun/23/sterling-floating-pound-decision){:target="_blank"}
[^aug]: [Bank of England, Monetary Policy Summary, August 2016](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2016/mpc-august-2016){:target="_blank"}
[^nov]: [Bank of England, Monetary Policy Summary, November 2017](https://www.bankofengland.co.uk/monetary-policy-summary-and-minutes/2017/november-2017){:target="_blank"}
[^growth]: [HM Treasury, The Growth Plan 2022](https://www.gov.uk/government/publications/the-growth-plan-2022-documents){:target="_blank"}
[^gilt]: [Bank of England, gilt market operation, 28 September 2022](https://www.bankofengland.co.uk/news/2022/september/bank-of-england-announces-gilt-market-operation){:target="_blank"}
[^reverse]: [HM Treasury, Chancellor's statement, 17 October 2022](https://www.gov.uk/government/speeches/chancellor-statement-17-october){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, August 1953 to December 2022, and the exchange rate up to 31 December 2025 for the second tab of the first chart; the Bank of England's daily 10-year nominal par yield of gilts, 2015 to 2022; the consumer price index of the Office for National Statistics, 2014 to 2019; the World Bank's monthly price of Brent crude for June 2016 and November 2017; exports, imports and the current account as a share of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, 2010 to 2019; and the closing levels of the FTSE 100 and FTSE 250, 2015 to 2017.

**How the series is built:** the BIS gives each currency against the US dollar, one figure per day. The share indices are price indices in pounds without dividends. Exports, imports and GDP are in pounds at the prices of each year. The consumer price index is published to one decimal, so an inflation rate computed from it can differ by 0.1 percentage point from the rate the statistics office publishes.

**What I did to it:** I took the inverse of the BIS rate to get dollars per pound and divided the euro's dollar rate by the pound's to get euros per pound. For the size of a move I took the daily percentage change of the dollar value of a pound and divided it by the standard deviation of the 252 daily changes before that day, and by the 5% value at risk of the same window. I multiplied each share index by the dollar rate of the same day and set all four lines to 100 on 23 June 2016, leaving out the days on which either London or the exchange rate has no quote. Inflation is the index against the same month a year before. The gap in trade is exports minus imports, both as a share of GDP. For the comparison with 2022 I counted trading days from the last quote before each fall and took the gilt yield as its change since that day.

**Limits:** the exchange rate is one figure per day, so the moves within the night of the count and within 7 October 2016 are not in it. The share indices leave out dividends, which understates the return in both currencies by the same amount. Yearly trade shares in current prices cannot separate prices from volumes, and nothing in these series separates the effect of the pound on inflation from that of the oil price. The decisions and quotes of the Bank of England and the Treasury come from the documents in the notes and not from the series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kristin Forbes, Ida Hjortsoe and Tsvetelina Nenova, "[The shocks matter: improving our estimates of exchange rate pass-through](https://www.bankofengland.co.uk/external-mpc-discussion-paper/2015/the-shocks-matter-improving-our-estimates-of-exchange-rate-pass-through){:target="_blank"}" (Bank of England External MPC Unit Discussion Paper No. 43, 2015), on why the effect of the pound on prices depends on what moved it. Benjamin Born, Gernot Müller, Moritz Schularick and Petr Sedláček, "[The Costs of Economic Nationalism: Evidence from the Brexit Experiment](https://academic.oup.com/ej/article/129/623/2722/5506774){:target="_blank"}" (The Economic Journal, 2019), an estimate of what the vote cost in output by the end of 2018. Markets Committee, "[The sterling 'flash event' of 7 October 2016](https://www.bis.org/publ/mktc09.htm){:target="_blank"}" (Bank for International Settlements, Markets Committee Papers No. 9, 2017), on the fall within minutes that a daily series does not show.

{% include ft-charts-script.html %}
