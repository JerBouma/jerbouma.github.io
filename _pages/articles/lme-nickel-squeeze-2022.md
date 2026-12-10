---
title: "The 2022 LME Nickel Squeeze: $101,365 and Cancelled Trades"
date: 2028-12-19 15:00:00 +0100
last_modified_at: 2028-12-19
permalink: /articles/lme-nickel-squeeze-2022
excerpt: "Nickel traded at $101,365 a tonne on the London Metal Exchange on 8 March 2022, 3.5 times its close of two trading days earlier. The exchange cancelled $13.4 billion of trades, and the average price of that month came to $33,924."
description: "The LME nickel squeeze of 2022 in data: nickel reached $101,365 a tonne on 8 March 2022, the exchange cancelled $13.4 billion of trades, and March averaged $33,924."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "One of the world's largest commodity exchanges let a price more than triple in two trading days, then decided that a morning of trading had not happened."
key_points:
  - "Three-month nickel on the London Metal Exchange went from a close of $28,919 a tonne on 4 March 2022 to $101,365 at 6.08am on 8 March, 3.5 times as much in two trading days."
  - "The exchange suspended nickel at 8.15am and cancelled $13.4 billion of trades, because margin calls at $80,000 would have come to about $20 billion and at least five members were expected to default."
  - "The average price of March 2022 was $33,924, a third of the peak, and by July 2022 nickel averaged $21,482, less than in the month before the squeeze."
cover:
  image: /assets/images/articles/lme-nickel-squeeze-2022/cover.jpg
  alt: "The curved stone and glass front of the office building at 10 Finsbury Square in London, with rows of blue windows that reflect the sky and the buildings across the street."
  credit: "10 Finsbury Square, London, the address of the London Metal Exchange, photo by Mark Hoogenboom, CC BY 2.0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:10_Finsbury_Square,_London.jpg"
  position: "50% 45%"
  creator: "Mark Hoogenboom"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

At 6.08am on 8 March 2022 a tonne of nickel for delivery in three months traded at $101,365 on the London Metal Exchange. On Friday 4 March it had closed at $28,919, so the price was 3.5 times as high after two trading days. The last $31,000 of that rise took 24 minutes, according to the [Final Notice](https://www.fca.org.uk/publication/final-notices/london-metal-exchange-2025.pdf){:target="_blank"} of the Financial Conduct Authority, the British regulator.

Why did the exchange cancel a morning of trading, and what was left of the price afterwards? Holders of large short positions had to buy nickel back in a market with hardly any sellers, and at the prices of that morning the members of the exchange would have owed about $20 billion in margin within hours. The exchange suspended nickel at 8.15am and cancelled every trade made since midnight, $13.4 billion in total. Very little was left of the price. March 2022 averaged $33,924 and by July nickel was cheaper than before the squeeze. The episode matters because every futures exchange rests on the same promise, that a clearing house stands behind each trade and collects margin to do so, and this is what happens when one price moves further than the members can pay for in a morning. I use the regulator's notice and the court judgments for the events, the monthly prices of the World Bank's Pink Sheet from January 1980 to December 2023, and the daily price of a nickel note in New York from February to April 2022.

## Nickel Reached $101,365 and the Month Averaged $33,924

Nickel had been rising for a year, on low stocks in the exchange's warehouses and then on the Russian invasion of Ukraine on 24 February 2022, because Russia is a large producer. On Monday 7 March the three-month contract closed at $48,078, a rise of 66% in one day. Trading opened again at 1am London time on Tuesday, the price passed $60,000 at 4.49am and reached $101,365 at 6.08am. The monthly record shows almost none of this:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the average price of each month in US dollars per tonne
nickel = economics.get_commodity_prices(commodity=["Nickel"])
data = nickel.loc["2015-01":"2023-12"]

# the same prices in dollars of December 2023
real_nickel = economics.get_commodity_prices(commodity=["Nickel"], deflate_with="United States")
real_data = real_nickel.loc["1980-01":"2023-12"]

march_2022 = nickel.loc["2022-03", "Nickel"]
rise_on_february = march_2022 / nickel.loc["2022-02", "Nickel"] - 1
peak_to_average = 101365 / march_2022
record_month = nickel["Nickel"].idxmax(), nickel["Nickel"].max()
```
{% endcapture %}
{% include ft-chart.html id="nk-price" src="/assets/data/article-charts.json" label="Average nickel price of each month in US dollars per tonne, January 2015 to December 2023, and in dollars of December 2023 from January 1980" code=code_price mcp="What was the monthly nickel price in US dollars per tonne from January 2015 to December 2023 according to the World Bank Pink Sheet, and what was it from January 1980 in real terms, deflated with United States consumer prices?" %}

**The average price of March 2022 was $33,924 a tonne, a third of the $101,365 that traded on the morning of 8 March.** That is 41.3% more than February's $24,016 and 83.7% more than the average of 2021, a large rise for one month and nowhere near the peak. The trades of that morning were cancelled and there was no trading for the next week, and a monthly average only counts prices that stood.

March 2022 was not the record either. Nickel averaged more in seven months between December 2006 and June 2007, with a high of $52,179 in May 2007. The second tab corrects for the rise in consumer prices. In dollars of December 2023 that month comes to $76,969, twice the $36,194 of March 2022.

It did not last. Nickel averaged $21,482 in July 2022, less than in February, and $16,461 in December 2023, which is 51.5% below March 2022 and 10.9% below the average of 2021.

## Nickel Rose 41% in a Month in Which Aluminium Rose 8%

The war explains a rise in nickel. It does not explain why nickel alone tripled. Russia is a large producer of aluminium and zinc as well, so those two are the fair comparison:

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

**From February to March 2022 the average nickel price rose 41.3%, against 9.5% for zinc and 7.8% for aluminium.** Copper rose 2.9% and tin did not move. With the average of 2021 at 100, nickel stood at 183.7 in March 2022 and aluminium at 141.5. The regulator's notice gives the same picture by the day. On 4 March nickel rose 7.4% while aluminium rose 0.2% and zinc 1.3%.

What nickel had and the others did not was a set of very large short positions. A short position is a sale of metal for future delivery, which a producer makes to fix the price of what it has yet to produce and which loses money when the price rises. The loss has to be paid in cash every day as margin. A lot of nickel is 6 tonnes, so the rise from $48,078 to $80,000 cost the seller of a single lot $191,532. A seller who cannot pay has to buy the contract back, that buying lifts the price, and the higher price brings the next margin call. This is a short squeeze.

The [High Court's judgment](https://caselaw.nationalarchives.gov.uk/ewhc/admin/2023/2969){:target="_blank"} of 29 November 2023 describes who was short. The claimants pointed at Tsingshan, a Chinese industrial group that uses nickel, and the independent review that the exchange ordered found several such holders. Of the ten largest short positions, three were held entirely over the counter, which means in private contracts outside the exchange, and five partly. The exchange could not see that part. According to the regulator's notice, the review found these positions and the margin calls missed on them to be a highly material cause of the speed and size of the rise.

The fall afterwards was shared. By July 2022 nickel was 36.7% below its March average and aluminium 31.2%, in a summer in which all five metals fell.

## New York Kept Trading and Gave the Rise Back in a Week

The exchange's own arithmetic decided what happened next. At the price of 7am on 8 March, about $80,000, its clearing house would have had to call $19.75 billion of extra margin by 9am. The calls of the Friday before, $3.5 billion in total, had been a record themselves. At least five members were expected to default and four more were at risk. The exchange suspended nickel at 8.15am, and at 12.05pm it cancelled all trades made after midnight and set margin on the close of 7 March. Trading started again on 16 March with a limit on how far the price could move in a day.

While London was closed, one small market for nickel stayed open. A note of Barclays that paid the return of nickel futures traded on the stock exchange in New York:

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

**The note closed at $67.50 on 7 March 2022, 69.5% above the Friday before, and at $43.00 on 15 March, the last day before London reopened, 36.3% lower.** Its rise on the Monday matches the 66% of the London contract, and 833,415 notes changed hands that day, 23 times the daily average of February.

On 8 March, with the London trades cancelled, the note closed at $63.25. A day later it lost 27.3%, and on 14 March it closed at $39.44, which is 1.0% below its close of 4 March.

I read this as support for the exchange's view that the prices of 8 March said little about nickel. Buyers and sellers who were free to trade took the whole rise of 7 March out again within a week, without a single trade in London. A note of caution is due here. This was a small security whose price can drift from the value of the futures behind it, and nobody could check that value on days without futures trading.

It does not settle whether the cancellation was right. Whoever sold at $80,000 or more that morning had taken a real risk and saw the profit removed. Elliott Associates claimed $456 million and Jane Street $15 million. The High Court dismissed both claims, and the Court of Appeal [dismissed Elliott's appeal](https://caselaw.nationalarchives.gov.uk/ewca/civ/2024/1168){:target="_blank"} on 7 October 2024. The regulator looked at the hours before the suspension. The exchange had automatic limits, called price bands, that reject trades too far from the last price. Its staff widened them through 7 March and switched them off at 4.49am on 8 March, with only a junior team in Hong Kong on duty and no senior manager told. The price went from $60,000 to $101,365 in the 79 minutes that followed. On 19 March 2025 the Financial Conduct Authority fined the exchange £9,245,900, and trading in Asian hours had only come back in March 2023.

## Then and Now: Tin Stopped Trading in 1985 and Lost 57%

The London Metal Exchange had stopped a metal once before, and that time the price did not come back. On 24 October 1985 the International Tin Council, a body of producing and consuming countries that bought tin to keep its price up, announced that it could not pay its debts to banks and metal brokers. It held more than 100,000 tonnes in metal and forward contracts, according to a [report by UNCTAD](https://unctad.org/system/files/official-document/pocomd54.en.pdf){:target="_blank"}, and it [defaulted on almost £900 million](https://www.ids.ac.uk/publications/the-collapse-of-the-international-tin-agreement){:target="_blank"}. Tin did not trade on the exchange again until June 1989. Both metals, counted in months from the last month before trading stopped:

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

**Tin averaged $12,391 a tonne in October 1985 and $5,378 in June 1986, a fall of 56.6% in eight months.** It did not recover. The best month of the next five years was April 1989 with $10,196, and the monthly average only passed that of October 1985 in February 2007, more than 21 years later. Nickel went the other way first, to 141.3 in the month after the suspension with February 2022 at 100. Twenty-one months on, nickel stood at 70.9 and tin at 51.7.

The two suspensions were each other's opposite. In 1985 a buyer who had held the price up ran out of money, so the price fell to where supply and demand put it without him and stayed there. It is what happened to the oil price [when OPEC decided not to cut output in 2014](/articles/oil-price-crash-2014), except that tin's supporter had borrowed to do it. In 2022 sellers ran out of money, the price was pushed up by their forced buying, and it came down once that buying stopped. That is my reading of the two lines, since the data shows the prices and not the positions behind them.

For a professional the price of a single metal against its peers is the first thing to watch. Nickel rising 7.4% on a day when aluminium rose 0.2% was visible before the weekend. The second is the margin a market has to find. Calls of $3.5 billion on a Friday and $5.1 billion on the Monday morning were both records, and several members paid late. The third cannot be watched from outside. Positions held over the counter moved the exchange's price in March 2022 without appearing in its books, and the exchange itself only saw them afterwards.


### Data and method

**Source:** monthly prices of nickel, aluminium, zinc, copper and tin are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1980 to December 2023. The nickel note is the iPath Bloomberg Nickel Subindex Total Return ETN (ticker JJN), daily closing price and volume from 1 February to 29 April 2022, via FinancialModelingPrep. The events, times, prices within the day and margin figures are from the Financial Conduct Authority's Final Notice to the London Metal Exchange of 19 March 2025 and from the judgments of the High Court ([2023] EWHC 2969 (Admin)) and the Court of Appeal ([2024] EWCA Civ 1168).

**How the series is built:** the Pink Sheet takes the London Metal Exchange's settlement price of each metal and averages it over the month, in US dollars per tonne. The prices quoted for 4, 7 and 8 March 2022 are those of the three-month contract, which is the most traded one and differs a little from the settlement price.

**What I did to it:** the real nickel price is the monthly price corrected with US consumer prices and expressed in dollars of December 2023. For the comparison of metals I set each to 100 at its own average of 2021. For tin and nickel I counted the months from October 1985 and February 2022 and set those months to 100. The cost per lot is the price difference times 6 tonnes.

**Limits:** monthly averages hide the days this article is about, and the cancelled trades are in no price series. The note in New York was small and its price is not the nickel price. The regulator gives $13.373 billion for the cancelled trades and the High Court around $12 billion. I used the first. The regulator also counts $3.5 billion of margin calls on 4 March where the court counts $2.6 billion for the call within that day. The independent review by Oliver Wyman is cited here through the judgment and the notice. The size of individual short positions was never published by the exchange and is left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Financial Conduct Authority, "[Final Notice: The London Metal Exchange](https://www.fca.org.uk/publication/final-notices/london-metal-exchange-2025.pdf){:target="_blank"}" (19 March 2025), with the hour-by-hour account of 7 and 8 March 2022. R (Elliott Associates and Jane Street) v The London Metal Exchange, "[[2023] EWHC 2969 (Admin)](https://caselaw.nationalarchives.gov.uk/ewhc/admin/2023/2969){:target="_blank"}" (29 November 2023), for the decision to cancel and the reasoning behind it. Michael Prest, "[The Collapse of the International Tin Agreement](https://www.ids.ac.uk/publications/the-collapse-of-the-international-tin-agreement){:target="_blank"}" (IDS Bulletin 17(4), 1986).

{% include ft-charts-script.html %}
