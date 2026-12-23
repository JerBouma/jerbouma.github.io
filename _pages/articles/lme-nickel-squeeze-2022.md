---
title: "The 2022 LME Nickel Squeeze: $101,365 and Cancelled Trades"
date: 2033-05-10 15:00:00 +0200
last_modified_at: 2030-12-17
permalink: /articles/lme-nickel-squeeze-2022
excerpt: "In March 2022 the price of nickel in London ran away overnight, and the exchange decided that a morning of trading would not count."
description: "The LME nickel squeeze of 2022 in data: nickel reached $101,365 a tonne on 8 March 2022, the exchange cancelled $13.4 billion of trades, and March averaged $33,924."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "In the first weeks of the war in Ukraine, one of the largest metal markets in the world had to decide whether a morning of trading had really happened."
cover:
  image: /assets/images/articles/lme-nickel-squeeze-2022/cover.jpg
  alt: "The curved stone and glass front of the office building at 10 Finsbury Square in London, with rows of blue windows that reflect the sky and the buildings across the street."
  credit: "10 Finsbury Square, London, the address of the London Metal Exchange, photo by Mark Hoogenboom, CC BY 2.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:10_Finsbury_Square,_London.jpg"
  position: "50% 45%"
  creator: "Mark Hoogenboom"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the first days of March 2022 the war in Ukraine was little more than a week old, and Western governments were putting sanctions on Russia, one of the largest producers of nickel. Nickel is the metal that goes into stainless steel and into the batteries of electric cars, and it had been getting scarce for a year already, with low stocks in the warehouses of the London Metal Exchange. That exchange is where producers and users of metals around the world agree on a price. Between Friday 4 March and the morning of Tuesday 8 March, the price of nickel ran out of control.

This is the story of the night from Monday to Tuesday, and of why the exchange decided afterwards that a whole morning of trading had not happened.

## A Night When the Price Ran Away

On Friday 4 March nickel rose far faster than the other metals, and on the Monday its price went up by about two thirds in a single day. Trading in London opened again at 1am on Tuesday 8 March, in the hours when traders in Asia are at work, and the price kept climbing. From shortly before 5am it rose by about $40,000 a tonne in less than an hour and a half. Just after 6am a tonne of nickel for delivery in three months changed hands at $101,365, more than three times the price of the Friday before.[^fca]

Almost none of that night made it into the price history:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the average price of each month in US dollars per tonne
nickel = economics.get_commodity_prices(commodity=["Nickel"])
data = nickel.loc["2015-01":"2023-12"]

# the same series up to December 2025, from its own instance so the real prices stay in dollars of December 2023
recent = Economics(start_date="2015-01-01", end_date="2025-12-31").get_commodity_prices(commodity=["Nickel"])
data_to_2025 = recent.loc["2015-01":"2025-12"]

# the same prices in dollars of December 2023
real_nickel = economics.get_commodity_prices(commodity=["Nickel"], deflate_with="United States")
real_data = real_nickel.loc["1980-01":"2023-12"]

march_2022 = nickel.loc["2022-03", "Nickel"]
rise_on_february = march_2022 / nickel.loc["2022-02", "Nickel"] - 1
peak_to_average = 101365 / march_2022
record_month = nickel["Nickel"].idxmax(), nickel["Nickel"].max()
december_2025_on_2021 = recent.loc["2025-12", "Nickel"] / nickel.loc["2021-01":"2021-12", "Nickel"].mean() - 1
```
{% endcapture %}
{% include ft-chart.html id="nk-price" src="/assets/data/article-charts.json" label="Average nickel price of each month in US dollars per tonne, January 2015 to December 2023 and to December 2025, and in dollars of December 2023 from January 1980" code=code_price mcp="What was the monthly nickel price in US dollars per tonne from January 2015 to December 2025 according to the World Bank Pink Sheet, and what was it from January 1980 to December 2023 in real terms, deflated with United States consumer prices?" %}

**The average price of March came to about a third of what was paid that morning.**

A monthly average only counts the trades that stood. The exchange cancelled that morning's trades and kept nickel closed for a week, so the World Bank's monthly series shows a large rise in March 2022 and nothing like the peak. It was not even a record month. In 2007, the year of the metals boom just before the financial crisis, nickel averaged more, and corrected for the rise in consumer prices, its best month then was worth about twice March 2022.

The high price did not last. By the summer of 2022 nickel was cheaper than before the squeeze, and in the years after it drifted lower. In December 2025 a tonne averaged $14,884, about a fifth below the average of 2021, the year before any of this happened.

## Nickel Had Sellers Who Could Not Pay

The war explains why metals rose, but it does not explain why nickel alone tripled. Russia is a large producer of aluminium and zinc as well, so they had every reason to rise with it:

{% capture code_metals %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

metals = ["Nickel", "Aluminum", "Zinc", "Copper", "Tin"]
prices = economics.get_commodity_prices(commodity=metals)

# each metal against its own average of 2021
index = prices / prices.loc["2021-01":"2021-12"].mean() * 100
data = index.loc["2021-01":"2023-12"]

march_on_february = prices.loc["2022-03"] / prices.loc["2022-02"] - 1
july_on_march = prices.loc["2022-07"] / prices.loc["2022-03"] - 1

# what a rise from $48,078 to $80,000 costs the seller of one lot of 6 tonnes
margin_per_lot = (80000 - 48078) * 6
```
{% endcapture %}
{% include ft-chart.html id="nk-metals" src="/assets/data/article-charts.json" label="Monthly prices of nickel, aluminium, zinc, copper and tin, January 2021 to December 2023, with the average of 2021 at 100" code=code_metals mcp="What were the monthly prices of nickel, aluminum, zinc, copper and tin from January 2021 to December 2023 according to the World Bank Pink Sheet, each indexed to 100 at its average of 2021?" %}

**In the month that nickel rose by about 40%, aluminium and zinc rose by less than a tenth.**

What nickel had and the others did not was a group of sellers with very large short positions. A short position is a sale of metal for delivery later, which a producer uses to fix the price of what it has yet to produce. When the price rises, the seller loses, and on an exchange that loss is paid in cash every day as margin to the clearing house, which stands behind every trade. A seller who can't pay has to buy the contract back. That buying lifts the price, and the higher price brings the next margin call. This is called a short squeeze.

The court case that followed shows who was short. Those who took the exchange to court pointed at Tsingshan, a Chinese stainless steel group that is also one of the world's largest nickel producers,[^tsingshan] and the independent review that the exchange ordered afterwards found several holders of large short positions.[^hc] Most of the ten largest short positions were held at least partly over the counter, in private contracts outside the exchange, which the exchange could not see. According to the regulator, the review concluded that these hidden positions, and the margin that was never demanded on them, were a major cause of how fast and how far the price rose.

## The Exchange Cancelled the Morning

By 7am the exchange could do the arithmetic. At a price of about $80,000, its clearing house would have had to ask its members for close to $20 billion of extra margin within two hours, and the calls of the Friday before had already been a record. Several members were expected to default, which means they could not pay, and more were at risk. A clearing house is there to make sure a trade gets paid when one side of it fails, and here several could fail at the same time.

At 8.15am the exchange suspended nickel. Shortly after noon it cancelled every trade made since midnight, about $13 billion of them, and based the margin on the price at which nickel had closed on the Monday. Nickel did not trade in London again for a week, and when it did there was a limit on how far the price could move in a day. One small market for nickel stayed open in New York, where Barclays had issued a note, a kind of debt security that pays the return of nickel futures (contracts to buy or sell nickel at a later date). It traded on the stock exchange:

{% capture code_days %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# the iPath Bloomberg Nickel Subindex Total Return ETN
toolkit = Toolkit(
    ["JJN"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-02-01",
    end_date="2022-04-29",
    benchmark_ticker=None,
)

history = toolkit.get_historical_data(period="daily")
close = history["Close"]
volume = history["Volume"]

rise_on_7_march = close.loc["2022-03-07"] / close.loc["2022-03-04"] - 1
fall_to_15_march = close.loc["2022-03-15"] / close.loc["2022-03-07"] - 1
volume_against_february = volume.loc["2022-03-07"] / volume.loc["2022-02-01":"2022-02-28"].mean()
```
{% endcapture %}
{% include ft-chart.html id="nk-days" src="/assets/data/article-charts.json" label="Closing price and number of notes traded of the iPath Bloomberg Nickel Subindex Total Return ETN, daily, 1 February to 29 April 2022" code=code_days mcp="What were the daily closing price and the volume of the iPath Bloomberg Nickel Subindex Total Return ETN (JJN) from 1 February to 29 April 2022?" %}

**Traders in New York gave back the whole rise within a week, without a single trade in London.**

The note rose about as much as the London contract on the Monday, and many times more notes than usual changed hands. Once London had cancelled the Tuesday's trades, it fell back over the next days, and by the following Monday it stood almost where it had been before the squeeze began. I read this as support for the exchange's view that the prices of that Tuesday morning said little about what nickel was worth. A note of caution is due here. This was a small security whose price can drift from the value of the futures behind it, and nobody could check that value on days without futures trading.

## The Courts Backed the Exchange and the Regulator Fined It

None of this settles whether the cancellation was fair. Whoever sold at $80,000 or more that morning had taken a real risk and saw the profit taken away. The investment firm Elliott Associates and the trading firm Jane Street took the exchange to court, with Elliott alone claiming $456 million. The High Court dismissed both claims in November 2023, and the Court of Appeal dismissed Elliott's appeal the year after.[^ca]

**The regulator found that the price had run with the exchange's safety limits switched off and nobody senior watching.**

The exchange had automatic limits, called price bands, that reject trades too far from the last price. Its staff had widened them through the Monday and switched them off just before 5am on the Tuesday, while only a junior team in Hong Kong was on duty. That was the moment the steepest part of the rise began. In March 2025 the Financial Conduct Authority, the British regulator, fined the exchange a little over £9 million.[^fca] Nickel trading in Asian hours had only been restored two years before the fine.

## Then and Now: Tin Stopped Trading in 1985 for More Than Three Years

The London Metal Exchange had stopped a metal once before. The International Tin Council, a body of producing and consuming countries, bought tin to keep its price up, and it borrowed from banks and metal brokers to do so. In October 1985 it announced that it could not pay its debts. It held more than 100,000 tonnes of tin in metal and forward contracts,[^unctad] and it defaulted on almost £900 million.[^ids] Tin did not trade on the exchange again for more than three years. Without its largest buyer, the price had nothing left to hold it:

{% capture code_tin %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

prices = economics.get_commodity_prices(commodity=["Tin", "Nickel"])
prices.index = prices.index.astype(str)


def around(series: pd.Series, month: str) -> pd.Series:
    """The series from 12 months before a month to 21 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position - 12 : position + 22]
    return (window / series.loc[month] * 100).set_axis(range(-12, 22))


data = pd.DataFrame({"Tin": around(prices["Tin"], "1985-10"), "Nickel": around(prices["Nickel"], "2022-02")})

tin = prices["Tin"].loc["1980-01":"1990-12"]
fall_to_june_1986 = tin.loc["1986-06"] / tin.loc["1985-10"] - 1
first_month_above = prices["Tin"].loc["1985-11":][prices["Tin"].loc["1985-11":] > tin.loc["1985-10"]].index[0]
```
{% endcapture %}
{% include ft-chart.html id="nk-tin" src="/assets/data/article-charts.json" label="Monthly prices of tin from October 1984 to July 1987 and of nickel from February 2021 to November 2023, by months from October 1985 and February 2022, with that month at 100, and the tin price from January 1980 to December 1990" code=code_tin mcp="What was the monthly tin price in US dollars per tonne from January 1980 to December 1990 according to the World Bank Pink Sheet, and the monthly nickel price from February 2021 to November 2023?" %}

**Tin lost more than half its price within a year, and it took more than twenty years to get back to where it had been.**

The two suspensions were each other's opposite. In 1985 a buyer who had held the price up ran out of money, so the price fell to where supply and demand put it without that buyer and stayed there. Something like it happened to the oil price [when OPEC decided not to cut output in 2014](/articles/oil-price-crash-2014), except that tin's supporter had borrowed money to hold the price up. In 2022 it was the sellers who ran out of money, their forced buying pushed the price up, and it came down once that buying stopped. That is my reading of the two lines, since the data shows the prices and not the positions behind them.

For a professional, the first warning in 2022 came before the weekend, when nickel rose far faster than aluminium and zinc, which the same war affected. Next to that, the margin calls were a signal of their own, since the calls of the Friday and of the Monday morning were both records and several members paid late. What nobody outside could watch were the positions held over the counter. They moved the exchange's price without appearing in its books, and the exchange itself only saw them afterwards.

[^fca]: [Financial Conduct Authority, Final Notice to the London Metal Exchange, 19 March 2025](https://www.fca.org.uk/publication/final-notices/london-metal-exchange-2025.pdf){:target="_blank"}
[^hc]: [High Court, R (Elliott Associates and Jane Street) v The London Metal Exchange, [2023] EWHC 2969 (Admin)](https://caselaw.nationalarchives.gov.uk/ewhc/admin/2023/2969){:target="_blank"}
[^tsingshan]: [Reuters, via Euronews, on Tsingshan's short position, 13 March 2022](https://www.euronews.com/next/2022/03/13/lme-nickel-tsingshan-focus){:target="_blank"}
[^ca]: [Court of Appeal, Elliott's appeal dismissed, [2024] EWCA Civ 1168](https://caselaw.nationalarchives.gov.uk/ewca/civ/2024/1168){:target="_blank"}
[^unctad]: [UNCTAD, report on the tin market after the crisis of 1985](https://unctad.org/system/files/official-document/pocomd54.en.pdf){:target="_blank"}
[^ids]: [Michael Prest, The Collapse of the International Tin Agreement, IDS Bulletin, 1986](https://www.ids.ac.uk/publications/the-collapse-of-the-international-tin-agreement){:target="_blank"}

### Data and method

**Source:** monthly prices of nickel, aluminium, zinc, copper and tin are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1980 to December 2023, and to December 2025 for the second tab of the first chart. The nickel note is the iPath Bloomberg Nickel Subindex Total Return ETN (ticker JJN), daily closing price and volume from 1 February to 29 April 2022, via FinancialModelingPrep. The events, times, prices within the day and margin figures are from the Financial Conduct Authority's Final Notice to the London Metal Exchange of 19 March 2025 and from the judgments of the High Court ([2023] EWHC 2969 (Admin)) and the Court of Appeal ([2024] EWCA Civ 1168).

**How the series is built:** the Pink Sheet takes the London Metal Exchange's settlement price of each metal and averages it over the month, in US dollars per tonne. The prices quoted for 4, 7 and 8 March 2022 are those of the three-month contract, which is the most traded one and differs a little from the settlement price.

**What I did to it:** the real nickel price is the monthly price corrected with US consumer prices and expressed in dollars of December 2023. The tab to December 2025 is the same nominal series, fetched separately so the real prices keep their base. For the comparison of metals I set each to 100 at its own average of 2021. For tin and nickel I counted the months from October 1985 and February 2022 and set those months to 100. The cost per lot is the price difference times 6 tonnes.

**Limits:** monthly averages hide the days this article is about, and the cancelled trades are in no price series. The note in New York was small and its price is not the nickel price. The regulator gives $13.373 billion for the cancelled trades and the High Court around $12 billion. I used the first. The regulator also counts $3.5 billion of margin calls on 4 March where the court counts $2.6 billion for the call within that day. The independent review by Oliver Wyman is cited here through the judgment and the notice. The size of individual short positions was never published by the exchange and is left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Financial Conduct Authority, "[Final Notice: The London Metal Exchange](https://www.fca.org.uk/publication/final-notices/london-metal-exchange-2025.pdf){:target="_blank"}" (19 March 2025), with the hour-by-hour account of 7 and 8 March 2022. R (Elliott Associates and Jane Street) v The London Metal Exchange, "[[2023] EWHC 2969 (Admin)](https://caselaw.nationalarchives.gov.uk/ewhc/admin/2023/2969){:target="_blank"}" (29 November 2023), for the decision to cancel and the reasoning behind it. Michael Prest, "[The Collapse of the International Tin Agreement](https://www.ids.ac.uk/publications/the-collapse-of-the-international-tin-agreement){:target="_blank"}" (IDS Bulletin 17(4), 1986).

{% include ft-charts-script.html %}
