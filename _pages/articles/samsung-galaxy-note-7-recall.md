---
title: "Samsung's Galaxy Note 7 Recall: Six Trillion Won, Then a Record"
seo_title: "Samsung Galaxy Note 7 Recall: Cost, Profit and Share Price"
date: 2032-10-05 15:00:00 +0200
last_modified_at: 2033-05-31
permalink: /articles/samsung-galaxy-note-7-recall
excerpt: "Samsung put the cost of ending the Galaxy Note 7 in October 2016 at about 6 trillion won of operating profit. Its profit for 2016 still beat 2015, and its shares ended the year 14% above their level before the recall."
description: "The Samsung Galaxy Note 7 recall of 2016: two recalls, the cost in operating profit, the share price against the KOSPI and the battery faults, with LG Chem and the Chevrolet Bolt."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Samsung's most expensive phone of 2016 had batteries that could catch fire. It fixed the phone once, the fix failed, and it had to take every one of them back."
cover:
  image: /assets/images/articles/samsung-galaxy-note-7-recall/cover.jpg
  alt: "Two swollen lithium-ion phone batteries stacked on a white surface, their silver casings bulging in the middle and their gold contacts on the left."
  credit: "Bloated rechargeable batteries, Tobias ToMar Maier, 2020, CC BY-SA 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Bloated_rechargeable_batteries.jpg"
  position: "50% 50%"
  creator: "Tobias ToMar Maier"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On 19 August 2016 Samsung Electronics put the Galaxy Note 7 on sale, its largest and most expensive phone of the year. Within two weeks there were reports of phones catching fire while they were charging. In early September Samsung stopped selling it and offered to replace the 2.5 million phones it had shipped to ten countries.[^end]

Samsung could have absorbed a recall of a few million phones. Then the replacements caught fire as well, and in October the company ended the phone altogether. What did that cost? By Samsung's own estimate, about 6 trillion won of operating profit over three quarters, a little over $5 billion. Yet its profit for 2016 was higher than in 2015, and its shares ended the year above where they stood before the recall. At a company with several large businesses, a failed product can spoil a quarter while the other businesses decide how the year turns out. The figures are Samsung's quarterly and yearly accounts for 2010 to 2025 and its share price in Seoul against the KOSPI, the main index of the Korean stock market, from July 2016 to the end of 2025.

## The Replacement Phones Burned Too

Samsung moved quickly on the first recall. It said the fault was in the battery, ordered the batteries for the new phones from another supplier and began swapping them within weeks. The shares fell 7% on 12 September, on a day the whole Korean market fell 2%.

At the start of October the replacements began to fail. A Southwest Airlines flight was evacuated because a Note 7 was smoking, more owners reported replacement phones catching fire, and Samsung stopped exchanging them. In the same week Elliott, an American hedge fund, proposed that Samsung split itself in two and pay its shareholders a large special dividend, and the shares closed at a record on 6 October.[^elliott] Five days later Samsung stopped making the Note 7 for good.[^end]

The shares took the end of the phone in one day and then moved on:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["005930.KS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-06-01", end_date="2025-12-31", benchmark_ticker="^KS11", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["005930.KS", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# Samsung Electronics and the KOSPI = 100 at their closes on 1 September 2016, the day before the recall
close = close.loc["2016-07-01":].dropna()
rebased = close / close.loc["2016-09-01"] * 100
to_2017 = rebased.loc[:"2017-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="gn7-price" src="/assets/data/article-charts.json" label="Share price of Samsung Electronics against the KOSPI, 1 September 2016 set to 100, July 2016 to 2017 and July 2016 to 2025" code=code_price mcp="What were the closing prices of Samsung Electronics (005930.KS) and the KOSPI (^KS11) on 1 September 2016, 12 September 2016, 6 October 2016, 10 and 11 October 2016, 29 December 2016 and 30 December 2025, from FinancialModelingPrep?" %}

On 11 October Samsung's shares fell 8%, the largest fall in a single day of that year. That was the moment investors saw the phone was gone for good, and it was about as far as the selling went. **By the end of 2016 Samsung's shares were 14% above where they stood the day before the first recall, while the KOSPI was back where it began.** My reading is that part of that gain came from Elliott's proposal, which raised hopes of higher payouts to shareholders, and most of it from the chip business, which had nothing to do with phones.

## About Six Trillion Won of Lost Profit

Operating profit is what a company earns from its business before interest and tax, and it is the figure Samsung used to put a price on the Note 7. Within a day of ending the phone, Samsung cut its estimate of operating profit for the third quarter of 2016 by 2.6 trillion won. It said this cut covered the direct cost of taking the Note 7 off the market.[^guidance] Two days later it said the phones it could no longer sell would cost it roughly another 3.5 trillion won, most of it in the last quarter of 2016 and the rest early in 2017.[^impact] Together that comes to about 6 trillion won.

In the quarterly accounts only one quarter shows a dent:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

quarters = Toolkit(["005930.KS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2017-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

quarterly = quarters.get_income_statement().T.astype(float)
quarterly.index = quarterly.index.astype(str)

# operating profit in trillions of won per quarter, 2015 to 2017
quarterly_profit = quarterly["Operating Income"].loc["2015Q1":"2017Q4"] / 1e12

years = Toolkit(["005930.KS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

yearly = years.get_income_statement().T.astype(float)
yearly.index = yearly.index.astype(str)

# operating profit and revenue in trillions of won per year, and the operating margin, 2010 to 2025
yearly_profit = yearly["Operating Income"].loc["2010":"2025"] / 1e12
yearly_revenue = yearly["Revenue"].loc["2010":"2025"] / 1e12
operating_margin = yearly_profit / yearly_revenue

# Samsung's own estimates of the profit it missed: 7.8 - 5.2 trillion won in the third quarter of 2016
# and about 3.5 trillion won in the two quarters after it, in dollars at the rate of 14 October 2016
won_per_dollar = Toolkit(["USDKRW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-10-10", end_date="2016-10-14", enforce_source="FinancialModelingPrep")

rate = won_per_dollar.get_historical_data()["Close"]["USDKRW"].iloc[-1]
cost_in_billions_of_dollars = ((7.8 - 5.2) + 3.5) * 1e12 / rate / 1e9
```
{% endcapture %}
{% include ft-chart.html id="gn7-profit" src="/assets/data/article-charts.json" label="Operating profit of Samsung Electronics in trillions of won, per quarter 2015 to 2017 and per year 2010 to 2025" code=code_profit mcp="What was the operating income of Samsung Electronics (005930.KS) in Korean won (currency KRW) for each quarter from 2015 to 2017, and its yearly operating income and revenue from 2010 to 2025, from FinancialModelingPrep?" %}

The third quarter of 2016 was Samsung's weakest in two years, and the quarter after it was its best in three. **Operating profit for 2016 as a whole came to 29 trillion won, about a tenth more than in 2015, with most of the cost of the Note 7 in it.** Samsung's chips and screens did the work. In the same quarter that its phone business lost the Note 7, the profit of its chip and display businesses rose, helped by sales of its most advanced memory chips, which store data in phones, computers and data centres.[^results] Next to that, Samsung expected the Galaxy S7, the phone it had launched in the spring, to bring the phone business back to the profit it had made a year earlier.

In 2017 operating profit almost doubled, to 54 trillion won, a record for Samsung, as the boom in memory chips went on. It has swung with chip prices since and fell sharply in 2023, when they collapsed. In 2025 Samsung's revenue was the highest in its history and operating profit was 44 trillion won. At the end of December 2025 the shares stood almost four times as high as the day before the first recall.

## Two Battery Makers, Two Different Faults

It was January 2017 before Samsung explained what had gone wrong, after a study by its own engineers and three outside testing firms. The batteries of the first phones came from Samsung SDI, an affiliate of Samsung Electronics, and were squeezed too tightly in one corner, so the electrodes inside could bend and touch. The batteries in the replacement phones came from Amperex Technology in Hong Kong. Some of those had welding faults, and some were missing a strip of insulating tape.[^cause] Samsung said nothing else in the phone was to blame and introduced an eight-step safety check for every battery it would use.

The second failure is what made the Note 7 so expensive. The first recall was a cost Samsung could plan for, as it swapped the batteries and kept selling. When the new batteries failed too, there was no fix left that customers would trust, and the product had to go. By then Samsung had taken back around 3 million phones. Samsung Electronics also carried the bill itself, as the phone and the brand were its own. I think the shares took the news so calmly because investors could see that the cost was large but limited to one phone and a few quarters. It was chips that decided Samsung's profit at the time.

## Then and Now: LG Chem and the Chevrolet Bolt

Five years later another Korean battery maker faced the same problem in a car. Several of General Motors' Chevrolet Bolts, its electric car for the mass market, had caught fire. GM traced the fires to two rare faults that had to be present in the same LG battery cell: a torn metal tab and a folded separator, the thin layer that keeps the electrodes apart. On Friday 20 August 2021 it recalled every Bolt it had ever built, at an expected cost of $1.8 billion. LG Chem, which owned LG Energy Solution, the maker of the cells, saw its shares fall 11% on the next day of trading in Seoul.

This time the supplier paid:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["051910.KS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-06-01", end_date="2021-10-29", benchmark_ticker="^KS11", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["051910.KS", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# LG Chem and the KOSPI = 100 at their closes on 20 August 2021, July to October 2021
close = close.loc["2021-07-01":"2021-10-29"].dropna()
rebased = close / close.loc["2021-08-20"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gn7-then-now" src="/assets/data/article-charts.json" label="Share price of LG Chem against the KOSPI, 20 August 2021 set to 100, July to October 2021" code=code_then_now mcp="What were the closing prices of LG Chem (051910.KS) and the KOSPI (^KS11) on 20 August 2021, 23 August 2021, 17 September 2021, 13 October 2021 and 29 October 2021, from FinancialModelingPrep?" %}

On 12 October 2021 LG Electronics agreed to pay GM up to $1.9 billion of the $2 billion the recall was then expected to cost.[^lg] **LG Energy Solution set money aside for its share in the third quarter of 2021, which turned the battery maker's profit into an operating loss of about 370 billion won.**[^lgq3] By the end of October LG Chem's shares were still 7% below their level before GM widened the recall, while the KOSPI was 3% below.

As at Samsung, a fault in a battery cell turned up in a product that was already with customers, and the fix had to cover every unit. The difference was who carried the bill. Samsung sold the phone under its own name and took the cost in its own accounts. GM had bought the batteries from outside suppliers and passed almost all of the cost on to them. After a recall like this I would look at three things: whether the first fix holds, who pays under the supply contract, and how large the faulty product is next to the rest of the business that has to absorb it.

[^end]: [Fortune, "Here's a Timeline of the Galaxy Note 7's Rise and Fall", 11 October 2016](https://fortune.com/2016/10/11/samsung-galaxy-note-7-timeline/){:target="_blank"}
[^elliott]: [Fortune (Reuters), "Samsung Shares Just Hit a Record High on Activist Hedge Fund Interest", 6 October 2016](https://fortune.com/2016/10/06/samsung-shares-record-high-elliot-activist-hedge-fund/){:target="_blank"}
[^guidance]: [Samsung Electronics, revised earnings guidance for the third quarter of 2016, 12 October 2016](https://news.samsung.com/global/samsung-electronics-announces-earnings-guidance-for-q3-2016){:target="_blank"}
[^results]: [Samsung Electronics, results for the third quarter of 2016, 27 October 2016](https://news.samsung.com/global/samsung-electronics-announces-third-quarter-results-2016){:target="_blank"}
[^impact]: [Samsung Electronics, "Samsung Electronics Estimates Mid-3 Trillion Won Negative Impact for Q4 2016 and Q1 2017 Due to Galaxy Note7 Discontinuation", 14 October 2016](https://news.samsung.com/global/samsung-electronics-estimates-mid-3-trillion-won-negative-impact-for-q4-2016-and-q1-2017-due-to-galaxy-note7-discontinuation){:target="_blank"}
[^cause]: [PCWorld, "Samsung investigation blames Galaxy Note7 explosions on faulty batteries", 23 January 2017](https://www.pcworld.com/article/411785/samsung-blames-batteries-from-two-makers-for-note7-explosions.html){:target="_blank"}
[^lgq3]: [Asia Economy, "LG Chem Q3 Operating Profit 726.6 Billion KRW... 20% YoY Decrease Due to Recall Provisions", 25 October 2021](https://www.asiae.co.kr/en/article/2021102516152870204){:target="_blank"}
[^lg]: [CNBC, "LG to pay up to $1.9 billion to General Motors over Bolt EV battery fires", 12 October 2021](https://www.cnbc.com/2021/10/12/lg-chem-to-pay-up-to-1point9-billion-to-gm-over-bolt-ev-battery-fires.html){:target="_blank"}

### Data and method

**Source:** the quarterly accounts of Samsung Electronics for 2015 to 2017 and its yearly accounts for 2010 to 2025, the daily closing prices of Samsung Electronics (005930.KS) and the KOSPI (^KS11) from 1 July 2016 to 30 December 2025, the won per dollar on 14 October 2016, and the daily closes of LG Chem (051910.KS) and the KOSPI from 1 July to 29 October 2021, all from FinancialModelingPrep. The dates of the recalls, the fires and the battery faults, Samsung's estimates of the cost, the GM recall and agreement and LG Energy Solution's result for the third quarter of 2021 follow the sources above.

**How the series is built:** Samsung and LG Chem report in Korean won, and their years end on 31 December. Operating profit is the operating income of the whole company as reported under international accounting standards; the data has no split by division. Samsung's prices are adjusted for its 50-for-1 share split of May 2018, and no price includes dividends.

**What I did to it:** Samsung and the KOSPI are set to 100 at their closes of 1 September 2016, the last day before the recall. Samsung's earlier record close was on 23 August 2016; the shares closed above it on 6 October 2016. On 12 September 2016 Samsung closed 7.0% lower and the KOSPI 2.3% lower; on 11 October 2016 Samsung closed 8.0% lower and the KOSPI 1.2% lower. On 29 December 2016 the two stood at 113.5 and 99.7, on 28 December 2017 at 160.6 and 121.4, and on 30 December 2025 at 377.8 and 207.3. Samsung's cost of about 6.1 trillion won is the 2.6 trillion won cut to its estimate for the third quarter of 2016, which held the direct cost of ending the phone, plus the 3.5 trillion won of lost sales it expected for the two quarters after it (about 2.5 trillion in the fourth quarter of 2016 and 1 trillion in the first of 2017), about $5.4 billion at 1,136 won per dollar. That puts about 5.1 trillion won of the cost in 2016. Operating profit was 5.2 trillion won in the third quarter of 2016, the lowest since the third quarter of 2014 (4.1 trillion), and 9.2 trillion in the fourth, the highest since the third quarter of 2013 (10.2 trillion); 26.4 trillion won in 2015, 29.2 trillion in 2016, 53.6 trillion in 2017 and 6.6 trillion in 2023; the 53.6 trillion of 2017 was above the earlier high of 36.8 trillion in 2013, and in 2025 revenue was 333.6 trillion won and operating profit 43.6 trillion, a margin of 13.1%. LG Chem and the KOSPI are set to 100 at their closes of 20 August 2021; LG Chem closed 11.1% lower on 23 August and stood at 93.1 on 29 October 2021, against 97.1 for the KOSPI. LG Energy Solution's operating loss of 372.8 billion won in the third quarter of 2021 is as LG Chem reported it; LG Chem's own operating profit for the second quarter of 2021 included about 1 trillion won from LG Energy Solution's settlement with SK Innovation, so a fall from that quarter would overstate the effect of the recall. The long price tab shows the last close of each week.

**Limits:** Samsung's figures for the cost of the Note 7 are its own estimates, partly of the direct cost and partly of sales it lost, not one charge in its accounts, and the accounts in the data don't show how much of each quarter came from chips or phones. The shares moved on Elliott's proposal and on chip prices in the same weeks, so the price chart shows the timing and not what caused each move. LG Chem also made chemicals, so its operating profit and share price reflect more than batteries.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Gregg Jarrell and Sam Peltzman (1985), "[The Impact of Product Recalls on the Wealth of Sellers](https://doi.org/10.1086/261313){:target="_blank"}", Journal of Political Economy 93(3), who found that shareholders of recalling companies lost far more than the direct cost of the recall; and George Hoffer, Stephen Pruitt and Robert Reilly (1988), "[The Impact of Product Recalls on the Wealth of Sellers: A Reexamination](https://doi.org/10.1086/261556){:target="_blank"}", Journal of Political Economy 96(3), who found much smaller effects for car recalls.

{% include ft-charts-script.html %}
