---
title: "Samsung's Galaxy Note 7 Recall: Six Trillion Won, Then a Record"
seo_title: "Samsung Galaxy Note 7 Recall: Cost, Profit and Share Price"
date: 2033-05-31 15:00:00 +0200
last_modified_at: 2033-05-31
permalink: /articles/samsung-galaxy-note-7-recall
excerpt: "Samsung put the cost of ending the Galaxy Note 7 in October 2016 at about 6 trillion won of operating profit. Its profit for 2016 still beat 2015, and its shares ended the year 13% above their level before the recall."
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

On 19 August 2016 Samsung Electronics put the Galaxy Note 7 on sale, its largest and most expensive phone of the year, and the reviews were very good. Within two weeks owners were posting pictures of phones that had burned while they were charging. On 2 September Samsung stopped selling it and offered to replace the 2.5 million phones it had made.[^recall]

Samsung could have absorbed a recall of a few million phones, but the replacements caught fire as well, and in October it ended the phone altogether. What did that cost? By Samsung's own estimate, about 6 trillion won of operating profit over three quarters, a little over $5 billion. Yet its profit for 2016 was higher than in 2015, and its shares ended the year above where they stood before the recall. At a company with several large businesses, a failed product can cost one quarter's profit while the other businesses decide how the year turns out. The figures are Samsung's quarterly and yearly accounts for 2010 to 2025 and its share price in Seoul against the KOSPI, the main index of the Korean stock market, from July 2016 to the end of 2025.

## The Replacement Phones Burned Too

The first recall went quickly. Samsung said the fault was in the battery, ordered the batteries for the new phones from another supplier and began swapping them within weeks. In the United States alone it had 92 reports of batteries overheating by the middle of September, including burns and fires in cars and a garage, and the US safety regulator made the recall formal.[^cpsc] The shares fell 7% on 12 September, on a day the whole Korean market fell 2%.

At the start of October the replacements began to fail. A Southwest Airlines flight was evacuated because a Note 7 was smoking, more owners reported replacement phones catching fire, and Samsung stopped exchanging them.[^end] In the same week Elliott, an American hedge fund, proposed that Samsung split itself in two and pay its shareholders a large special dividend, and the shares closed at a record on 6 October.[^elliott] Five days later Samsung stopped making the Note 7 for good.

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

On 11 October Samsung's shares fell 8%, the largest fall in a single day of that year. That was the moment investors saw the phone was gone for good, and it was about as far as the selling went. **By the end of 2016 Samsung's shares were 13% above where they stood the day before the first recall, while the KOSPI was back where it began.** My reading is that part of that came from Elliott's proposal, which raised hopes of higher payouts to shareholders, and most of it from a part of Samsung that had nothing to do with phones.

## About Six Trillion Won of Lost Profit

Operating profit is what a company earns from its business before interest and tax, and it is the figure Samsung used to put a price on the Note 7. The day after it ended the phone, Samsung cut its estimate for the third quarter of 2016 from 7.8 trillion won to 5.2 trillion.[^guidance] Two days later it said it expected to miss out on roughly another 3.5 trillion won in the two quarters after that, from phones it would no longer sell and the cost of taking back the ones it had.[^impact] Together that comes to about 6 trillion won.

The cost shows up in one quarter, and the quarters around it hardly notice:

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

The third quarter of 2016 was Samsung's weakest in two years, and the quarter after it was its best in three. **Operating profit for 2016 as a whole came to 29 trillion won, about a tenth more than in 2015, with the whole cost of the Note 7 in it.** Memory chips were the reason. Prices for the chips that store data in phones, computers and data centres were rising fast in the second half of 2016, and Samsung was the largest maker of them. Next to that, the Galaxy S7, the phone it had launched in the spring, kept selling well.

In 2017 operating profit almost doubled, to 54 trillion won, as the chip boom went on. It has swung with chip prices since: in 2023, when they collapsed, Samsung earned less than 7 trillion won. In 2025 its revenue was about 334 trillion won, its highest ever, and its operating profit 44 trillion won, about 13 won on every 100 won of sales. At the end of December 2025 the shares stood almost four times as high as the day before the first recall.

## Two Battery Makers, Two Different Faults

Samsung only explained what went wrong in January 2017, after a study by its own engineers and three outside testing firms. The batteries of the first phones, most of them made by Samsung SDI, a company in the same Samsung group, were too tight a fit in one corner, so the electrodes inside could bend and touch. The replacements came from Amperex Technology in Hong Kong. Some of those had welding faults, and some were missing a strip of insulating tape.[^cause] Samsung said nothing else in the phone was to blame and introduced an eight-step safety check for every battery it would use.

The second fault is what made the Note 7 so expensive. The first recall was a cost Samsung could plan for, as it swapped the batteries and kept selling. When the new batteries failed too, there was no fix left that customers would trust, and the product had to go. By then Samsung had taken back around 3 million phones. It also carried the bill itself, as the phone, the brand and one of the two suppliers were all part of the same group. I think this is why the shares took the news so calmly. Investors could see the cost was large but limited to one phone and a few quarters, while the business that decided Samsung's profit at the time was making chips.

## Then and Now: LG Chem and the Chevrolet Bolt

Five years later another Korean battery maker faced the same problem in a car. Several of General Motors' Chevrolet Bolts, its electric car for the mass market, had caught fire. GM and LG traced the fires to two rare faults in LG's battery cells, a torn tab and a folded separator inside the same cell, and on Friday 20 August 2021 GM recalled every Bolt it had ever built. That added $1 billion to a recall that had already cost it $800 million.[^bolt] LG Chem, which owned LG Energy Solution, the maker of the cells, saw its shares fall 11% on the next day of trading in Seoul.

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

quarters = Toolkit(["051910.KS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2022-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = quarters.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# operating profit in trillions of won per quarter, 2020 to 2022
operating_profit = income["Operating Income"].loc["2020Q1":"2022Q4"] / 1e12
```
{% endcapture %}
{% include ft-chart.html id="gn7-then-now" src="/assets/data/article-charts.json" label="Share price of LG Chem against the KOSPI, 20 August 2021 set to 100, July to October 2021, and LG Chem's operating profit in trillions of won per quarter, 2020 to 2022" code=code_then_now mcp="What were the closing prices of LG Chem (051910.KS) and the KOSPI (^KS11) on 20 August 2021, 23 August 2021, 17 September 2021, 13 October 2021 and 29 October 2021, and LG Chem's operating income in Korean won (currency KRW) for each quarter from 2020 to 2022, from FinancialModelingPrep?" %}

On 12 October 2021 LG agreed to pay GM up to $1.9 billion of the $2 billion the recall was then expected to cost.[^lg] **LG Chem's operating profit fell by about two thirds from the second quarter of 2021 to the third, the quarter in which GM widened the recall.** By the end of October its shares were still 7% below their level before GM widened the recall, against 3% for the KOSPI.

As at Samsung, a fault in a battery cell turned up in a product sold across the world, and the fix had to cover every unit. The difference was who carried the bill. Samsung made the phone and owned one of its suppliers, so the cost stayed in its own accounts. GM had a contract with an outside supplier and passed almost all of it on. After a recall like this I would look at three things: whether the first fix holds, who pays under the supply contract, and how large the faulty product is next to the rest of the business that has to absorb it.

[^recall]: [Fortune, "Samsung Galaxy Note 7 recall: CPSC makes it official", 16 September 2016](https://fortune.com/2016/09/16/samsung-galaxy-note-recall/){:target="_blank"}
[^cpsc]: [US Consumer Product Safety Commission, "Samsung Recalls Galaxy Note7 Smartphones", 15 September 2016](https://www.cpsc.gov/en/Recalls/2016/Samsung-Recalls-Galaxy-Note7-Smartphones/){:target="_blank"}
[^end]: [Fortune, "Here's a Timeline of the Galaxy Note 7's Rise and Fall", 11 October 2016](https://fortune.com/2016/10/11/samsung-galaxy-note-7-timeline/){:target="_blank"}
[^elliott]: [Fortune (Reuters), "Samsung Shares Just Hit a Record High on Activist Hedge Fund Interest", 6 October 2016](https://fortune.com/2016/10/06/samsung-shares-record-high-elliot-activist-hedge-fund/){:target="_blank"}
[^guidance]: [Samsung Electronics, revised earnings guidance for the third quarter of 2016, 12 October 2016](https://news.samsung.com/global/samsung-electronics-announces-earnings-guidance-for-q3-2016){:target="_blank"}
[^impact]: [Samsung Electronics, "Samsung Electronics Estimates Mid-3 Trillion Won Negative Impact for Q4 2016 and Q1 2017 Due to Galaxy Note7 Discontinuation", 14 October 2016](https://news.samsung.com/global/samsung-electronics-estimates-mid-3-trillion-won-negative-impact-for-q4-2016-and-q1-2017-due-to-galaxy-note7-discontinuation){:target="_blank"}
[^cause]: [PCWorld, "Samsung investigation blames Galaxy Note7 explosions on faulty batteries", 23 January 2017](https://www.pcworld.com/article/411785/samsung-blames-batteries-from-two-makers-for-note7-explosions.html){:target="_blank"}
[^bolt]: [CNBC, "GM to spend $1 billion to expand Chevy Bolt EV recall due to fires", 20 August 2021](https://www.cnbc.com/2021/08/20/gm-to-spend-1-billion-to-expand-chevy-bolt-ev-recall-due-to-fires.html){:target="_blank"}
[^lg]: [CNBC, "LG to pay up to $1.9 billion to General Motors over Bolt EV battery fires", 12 October 2021](https://www.cnbc.com/2021/10/12/lg-chem-to-pay-up-to-1point9-billion-to-gm-over-bolt-ev-battery-fires.html){:target="_blank"}

### Data and method

**Source:** the quarterly accounts of Samsung Electronics for 2015 to 2017 and its yearly accounts for 2010 to 2025, the daily closing prices of Samsung Electronics (005930.KS) and the KOSPI (^KS11) from 1 July 2016 to 30 December 2025, the won per dollar on 14 October 2016, and the daily closes of LG Chem (051910.KS) and the KOSPI from 1 July to 29 October 2021 with LG Chem's quarterly accounts for 2020 to 2022, all from FinancialModelingPrep. The dates of the recalls, the fires and the battery faults, Samsung's estimates of the cost and the GM recall and agreement follow the sources above.

**How the series is built:** Samsung and LG Chem report in Korean won, and their years end on 31 December. Operating profit is the operating income of the whole company as reported under international accounting standards; the data has no split by division. Samsung's prices are adjusted for its 50-for-1 share split of May 2018, and no price includes dividends.

**What I did to it:** Samsung and the KOSPI are set to 100 at their closes of 1 September 2016, the last day before the recall. Samsung's earlier record close was on 23 August 2016; the shares closed above it on 6 October 2016. On 12 September 2016 Samsung closed 7.0% lower and the KOSPI 2.3% lower; on 11 October 2016 Samsung closed 8.0% lower and the KOSPI 1.2% lower. On 29 December 2016 the two stood at 113.5 and 99.7, on 28 December 2017 at 160.6 and 121.4, and on 30 December 2025 at 377.8 and 207.3. Samsung's cost of about 6.1 trillion won is the 2.6 trillion won cut to its estimate for the third quarter of 2016 plus the 3.5 trillion won it expected for the two quarters after it, about $5.4 billion at 1,136 won per dollar. Operating profit was 5.2 trillion won in the third quarter of 2016, the lowest since the third quarter of 2014 (4.1 trillion), and 9.2 trillion in the fourth, the highest since the third quarter of 2013 (10.2 trillion); 26.4 trillion won in 2015, 29.2 trillion in 2016, 53.6 trillion in 2017 and 6.6 trillion in 2023; in 2025 revenue was 333.6 trillion won and operating profit 43.6 trillion, a margin of 13.1%. LG Chem and the KOSPI are set to 100 at their closes of 20 August 2021; LG Chem closed 11.1% lower on 23 August and stood at 93.1 on 29 October 2021, against 97.1 for the KOSPI. Its operating profit was 2.14 trillion won in the second quarter of 2021 and 0.73 trillion in the third. The long price tab shows the last close of each week.

**Limits:** Samsung's figures for the cost of the Note 7 are its own estimates of profit it missed, not one charge in its accounts, and the accounts don't show how much of each quarter came from chips or phones. The shares moved on Elliott's proposal and on chip prices in the same weeks, so the price chart shows the timing and not what caused each move. LG Chem also made chemicals, so its operating profit and share price reflect more than batteries.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Gregg Jarrell and Sam Peltzman (1985), "[The Impact of Product Recalls on the Wealth of Sellers](https://doi.org/10.1086/261313){:target="_blank"}", Journal of Political Economy 93(3), who found that shareholders of recalling companies lost far more than the direct cost of the recall; and George Hoffer, Stephen Pruitt and Robert Reilly (1988), "[The Impact of Product Recalls on the Wealth of Sellers: A Reexamination](https://doi.org/10.1086/261556){:target="_blank"}", Journal of Political Economy 96(3), who found much smaller effects for car recalls.

{% include ft-charts-script.html %}
