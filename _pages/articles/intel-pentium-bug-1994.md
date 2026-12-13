---
title: "Intel's Pentium Bug: The Charge Passed, Margins Kept Falling"
date: 2027-09-07 15:00:00 +0200
last_modified_at: 2027-09-07
permalink: /articles/intel-pentium-bug-1994
excerpt: "The Pentium bug of 1994 cost Intel $475 million, and its shares fell 13% in four weeks. They were back within three weeks and the next quarter was a record, while the gross margin kept falling for another year."
description: "The Pentium FDIV bug cost Intel $475 million in 1994 and its shares fell 13%. Profit hit a record one quarter later, but gross margin fell for another year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A division error that almost nobody would ever run into led to one of the best-known product recalls in computing. Intel paid the bill in one quarter, and the larger change in its accounts had little to do with it."
key_points:
  - "Intel's shares fell 13% between 21 November and 19 December 1994, about $3.4 billion of market value, and were back above their old level on 10 January 1995."
  - "The $475 million charge took about $300 million off net income. Without it, the fourth quarter of 1994 would have been Intel's best up to then, and the first quarter of 1995 was a record of $889 million."
  - "The gross margin went from 63% in 1993 to 52% in 1994. The charge explains about 4 of those 11 percentage points, and in the fourth quarter of 1995 the margin was down to 48% without any charge."
cover:
  image: /assets/images/articles/intel-pentium-bug-1994/cover.jpg
  alt: "A microscope photo of the surface of a Pentium chip, with green, yellow, pink and blue blocks of circuits separated by fine lines."
  credit: "The circuits of an Intel Pentium (P54C, 100 MHz), cropped from a photo by Pauli Rautakorpi, 11 June 2013, CC BY 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Intel_Pentium_P54C_die.jpg"
  position: "50% 50%"
  creator: "Pauli Rautakorpi"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

On 21 November 1994 Intel's shares closed at $66.13. On 19 December they closed at $57.81, which is 13% lower, while the S&P 500 hardly moved in those four weeks.

The news of those weeks was a mistake in how the Pentium, Intel's newest processor, divided certain numbers. So how much did the bug cost Intel? The bill was $475 million before tax, and it was paid in a single quarter. The shares were back above their old level on 10 January 1995, and the first quarter of 1995 was the most profitable in the company's history up to then. The gross margin, however, kept falling for another year, which had little to do with the bug. This is useful to anyone who has to judge a one-off charge, because such a charge draws all the attention to itself and can hide a slower change underneath. I use Intel's quarterly statements from 1993 to 1996, its share price and its own reports from that time.

## The Shares Fell 13% and Were Back in Three Weeks

Thomas Nicely, a mathematics professor in Virginia, found in 1994 that his Pentium gave a wrong answer for some divisions, and wrote about it to a group of people on 30 October. A trade journal published the story on 7 November, and CNN followed on 22 November. Intel had known about the flaw since the summer. It considered it harmless and only offered a new chip to people who could show that they needed one.

That policy ended after IBM announced on 12 December that it would stop shipping computers with a Pentium. Intel and the S&P 500, both set to 100 on the day before the CNN report, with the lowest point a week after IBM's decision:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1993-12-01", end_date="1996-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 21 November 1994, the last close before the CNN report
rebased = prices / prices.loc["1994-11-21"] * 100
four_months = rebased.loc["1994-10-28":"1995-02-28"]

fall = prices.loc["1994-12-19"] / prices.loc["1994-11-21"] - 1
fall_from_october = prices.loc["1994-12-19"] / prices.loc["1994-10-28"] - 1
daily_change = prices["INTC"].pct_change().loc[["1994-12-12", "1994-12-20"]]
change_in_1995 = prices.loc["1995-12-29"] / prices.loc["1994-12-30"] - 1

# market value lost, in billions of dollars: closing prices of the time and 413 million shares (Form 10-K for 1994)
lost_value = (66.13 - 57.81) * 413 / 1000
```
{% endcapture %}
{% include ft-chart.html id="pbug-price" src="/assets/data/article-charts.json" label="Closing prices of Intel and the S&P 500, daily from October 1994 to February 1995 and weekly from 1994 to 1996, with 21 November 1994 set to 100" code=code_price mcp="What were the closing prices of Intel (INTC) and the S&P 500 (^GSPC) on 21 November 1994, 19 December 1994, 10 January 1995 and 29 December 1995?" %}

The two companies disagreed on how often an ordinary user would notice. Intel said once in 27,000 years, and IBM said it could be once every 24 days for someone who works with spreadsheets. Most analysts thought IBM's number was far too high, according to The Wall Street Journal, but by then the numbers no longer mattered much. On 20 December Intel offered a new chip to every owner who wanted one, and apologised for a policy that to some people had seemed "arrogant and uncaring". The shares rose 6% that day.

**The fall of 13% was worth about $3.4 billion, roughly eleven times what the bug cost Intel after tax.** My reading is that investors worried about more than the price of some replacement chips, such as the name Intel had built with its Intel Inside advertisements. I measure from 21 November, Intel's highest close of that quarter. From 28 October, before Nicely's message, the fall was only 7%. Three weeks after the low the shares had made up all of it. In 1995 the shares rose 78% and the S&P 500 34%.

## One Charge Cost Intel One Quarter

Intel announced the amount on 17 January 1995, together with its yearly results. Its net income per quarter, with the charge after tax stacked on the fourth quarter of 1994:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1992-01-01", end_date="1996-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T / 1e6
income.index = income.index.astype(str)
net_income = income["Net Income"].loc["1993Q1":]
revenue = income["Revenue"].loc["1993Q1":]

# $475 million before tax, at Intel's tax rate of 36.5% for 1994
charge_after_tax = 475 * (1 - 0.365)
without_charge = net_income["1994Q4"] + charge_after_tax
```
{% endcapture %}
{% include ft-chart.html id="pbug-profit" src="/assets/data/article-charts.json" label="Intel's net income with the Pentium charge after tax, and its revenue, in billions of dollars per quarter, 1993 to 1996" code=code_profit mcp="What were the quarterly revenue and net income of Intel (INTC) from the first quarter of 1993 to the fourth quarter of 1996?" %}

Net income went to $372 million from $659 million a quarter earlier, the lowest since the third quarter of 1992. **Without the charge it would have been about $674 million, the best quarter Intel had ever had.** Sales didn't suffer either. Revenue rose 13% in the same quarter, and the number of Pentiums shipped roughly doubled, in the middle of all the bad news.

One quarter later Intel earned $889 million. The charge was never repeated, and at the start of 1995 the company held $4.5 billion in cash and investments, so it could easily pay for it.

It would have been a different story two years earlier. The $300 million after tax is more than Intel earned in any of the first three quarters of 1992.

## Most Owners Kept the Flawed Chip

What did the $475 million pay for? About half of it was for chips that had never been sold. When Intel switched to the corrected version it had an estimated 1.5 million flawed Pentiums in stock, and these were written off.

The other half was for replacements, and fewer people asked for one than you might expect. The Wall Street Journal looked into it in April 1995, when there were an estimated 5.5 million computers with the flaw. Of the consumers, who owned more than two thirds of them, at most 3% had asked for a new chip. Large companies returned about a quarter of theirs. **In total less than 10% came back, or around half a million chips.**

Intel never published its own count, and other estimates were higher. The Microprocessor Report expected 1.5 million returns in January 1995, and also noted that home users were unlikely to take the trouble. If the newspaper's figure is right, most people wanted to know that they could get a new chip and then left the old one where it was. Intel could have had that effect in November, and that would probably have cost it far less goodwill.

Johnson & Johnson is a useful comparison, because it [recalled its Tylenol capsules within days in 1982](/articles/tylenol-recall-1982). Seven people had died there, while the Pentium usually got the ninth or tenth digit of an answer wrong. Intel was probably right that it was a small technical problem. But its customers saw a company that decided for them whether their computer was good enough.

## The Margin Fell Further Without Any Bug

The chart of net income makes it look as if everything was back to normal in 1995. Intel's gross margin, the part of revenue that is left after the cost of making the product, says otherwise. As reported and without the charge, with the longer history in the second tab:

{% capture code_margin %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

def gross_margin(start, end, quarterly):
    toolkit = Toolkit(["INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, quarterly=quarterly, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T
    income.index = income.index.astype(str)
    return income["Gross Profit"] / income["Revenue"], income

# 1993 from Intel's Form 10-K for 1994, in millions of dollars: cost of sales including depreciation
revenue_1993 = pd.Series([2023, 2130, 2240, 2389], index=["1993Q1", "1993Q2", "1993Q3", "1993Q4"])
cost_1993 = pd.Series([718, 766, 833, 935], index=revenue_1993.index)

per_quarter, income = gross_margin("1994-01-01", "1996-12-31", True)
per_quarter = pd.concat([1 - cost_1993 / revenue_1993, per_quarter])
without_charge = per_quarter.copy()
without_charge["1994Q4"] = (income.loc["1994Q4", "Gross Profit"] + 475e6) / income.loc["1994Q4", "Revenue"]

per_year, income = gross_margin("1994-01-01", "2025-12-31", False)
per_year = pd.concat([pd.Series({"1993": 1 - 3252 / 8782}), per_year])

# the fall from 1993 to 1994, split into the charge and everything else
from_charge = 475e6 / income.loc["1994", "Revenue"]
everything_else = per_year["1993"] - per_year["1994"] - from_charge
```
{% endcapture %}
{% include ft-chart.html id="pbug-margin" src="/assets/data/article-charts.json" label="Intel's gross margin per quarter, as reported and without the Pentium charge, 1993 to 1996, and per year, 1993 to 2025" code=code_margin mcp="What was the gross margin of Intel (INTC) in each year from 1994 to 2025?" %}

The margin went from 63% in 1993 to 52% in 1994, a fall of 11 percentage points. **The charge explains about 4 of them, and the other 7 come from the normal business.** Intel itself names higher volumes, a different mix of products and the start-up costs of new factories. Its sales of motherboards also grew quickly, and those have lower margins than processors.

This continued after the charge was gone. The margin was 55% in the first quarter of 1995 and 48% in the fourth, when Intel also had to write down purchased components. It only turned in 1996, and reached 63% again in the last quarter of that year. By then Intel sold more than three times as much as at the start of 1993.

Anyone who compared the yearly figures would have seen 52% in both 1994 and 1995 and could have called it stable. But 1994 includes the charge and 1995 doesn't. On the same basis the margin went from 56% to 52%.

The longer series puts the bug in its place. Intel's gross margin was highest in 2010, at 66%. In 2025 it was 34.8%, on revenue of $52.9 billion and a net loss of $0.3 billion. That is lower than the 37.3% of the quarter with the Pentium charge.

## Then and Now: Samsung's Chips Paid for the Note 7

On 2 September 2016 Samsung Electronics recalled 2.5 million Galaxy Note 7 phones, because the batteries could catch fire. Some of the replacements caught fire as well, and on 11 October it ended production for good. The shares fell 8% that day. The operating profit of its phone and chip divisions per quarter, with the share price in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["005930.KS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2017-12-31", benchmark_ticker="^KS11", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)
rebased = prices / prices.loc["2016-10-10"] * 100
change_on_the_day = prices["005930.KS"].pct_change().loc["2016-10-11"]
change_to_2017 = prices.loc["2017-12-28"] / prices.loc["2016-10-10"] - 1

# operating profit in trillions of won per quarter, Samsung's quarterly results for 2016 and 2017
divisions = pd.DataFrame(
    {"Mobile": [3.89, 4.32, 0.10, 2.50, 2.07, 4.06, 3.29, 2.42], "Chips": [2.63, 2.64, 3.37, 4.95, 6.31, 8.03, 9.96, 10.90]},
    index=pd.period_range("2016Q1", "2017Q4", freq="Q"),
)
```
{% endcapture %}
{% include ft-chart.html id="pbug-then-now" src="/assets/data/article-charts.json" label="Operating profit of Samsung Electronics' mobile and chip divisions in trillions of won per quarter, 2016 to 2017, and its share price against the KOSPI, with 10 October 2016 set to 100" code=code_then_now mcp="What were the closing prices of Samsung Electronics (005930.KS) on 10 October 2016, 11 October 2016, 30 November 2016 and 28 December 2017?" %}

The profit of the mobile division went from 4.3 trillion won to 0.1 trillion in one quarter. Samsung lowered its estimate for the whole company from 7.8 to 5.2 trillion won within a week, and expected to miss about another 3.5 trillion in the two quarters after it.

The shares were back at their old level on 30 November. **Three quarters after the recall the phones earned 4.1 trillion won again, but by then the chips earned twice as much.** Demand for memory chips was strong, and at the end of 2017 the shares were 52% above their level of 10 October 2016, against 20% for the KOSPI.

There is one clear difference. Intel repaired its product and grew with it, while Samsung had to take the phone off the market and was carried by another division. In both cases demand was strong enough to cover the bill within a quarter or two.

After a charge like this I would do two sums. The first is the charge after tax against the fall in market value, because a large gap suggests that investors worry about the company's name as well. The second is the margin with the charge taken out, compared with the quarters before and after it. At Intel the first sum showed a fall that turned out to be far too large, and the second showed a decline that the recall had covered up. These are two companies with strong demand, so I wouldn't assume that a recall passes this quickly when sales are flat.

### Data and method

**Source:** Intel's share price and statements and Samsung's share price are from FinancialModelingPrep. The charge is in Intel's press release of [17 January 1995](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-95-000001/EX-99.txt){:target="_blank"} and the replacement policy in that of [20 December 1994](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-94-000018/EX-99.txt){:target="_blank"}. The figures for 1993, the closing prices of the time and the reasons for the lower margin are from Intel's annual reports for [1994](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-95-000004/EX-13.txt){:target="_blank"} and [1995](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-96-000002/EX-13.txt){:target="_blank"}. The number of chips returned, the stock of flawed chips and IBM's estimate are from [The Wall Street Journal](https://sites.pitt.edu/~mitnick/EBEweb/Pentiumkeep95.html){:target="_blank"} (13 April 1995), and the higher estimate is from the [Microprocessor Report](https://www.cecs.uci.edu/~papers/mpr/MPR/MSB/0901msb.pdf){:target="_blank"} (January 1995). Samsung's figures are from its results for the quarters of 2016 ([second](https://news.samsung.com/global/samsung-electronics-announces-2016-second-quarter-results){:target="_blank"} and [third](https://news.samsung.com/global/samsung-electronics-announces-third-quarter-results-2016){:target="_blank"}) and [2017](https://news.samsung.com/global/samsung-electronics-announces-fourth-quarter-and-fy-2017-results){:target="_blank"}, its [revised estimate](https://news.samsung.com/global/samsung-electronics-announces-earnings-guidance-for-q3-2016){:target="_blank"} of 12 October 2016 and its [statement](https://news.samsung.com/global/samsung-electronics-estimates-mid-3-trillion-won-negative-impact-for-q4-2016-and-q1-2017-due-to-galaxy-note7-discontinuation){:target="_blank"} of 14 October 2016. The recall is described by [Fortune](https://fortune.com/2016/10/11/samsung-galaxy-note-7-timeline/){:target="_blank"}.

**How the series is built:** the quarters are Intel's fiscal quarters, which end within a week of the calendar quarter. The database leaves depreciation out of the cost of sales before 1994, so the gross margin of 1993 comes from Intel's annual report. Share prices are adjusted for later splits.

**What I did to it:** Intel is set to 100 on 21 November 1994 and Samsung on 10 October 2016. The charge after tax uses Intel's tax rate of 36.5% for 1994. The lost market value is the difference between the two closing prices of the time, times the 413 million shares at the end of 1994. The margin without the charge adds $475 million to the gross profit.

**Limits:** Intel booked a small part of the charge as lower revenue and didn't say how much, so the margin without the charge is slightly off. The share of chips that came back is an estimate by a newspaper. The share price shows when investors changed their minds, and the link with the news of those days is my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same prices and statements. The figures for 1993 and the profit of Samsung's divisions are only in the companies' reports, and are written out in the code.

**Further reading:** Ken Shirriff, "[Intel's $475 million error: the silicon behind the Pentium division bug](https://www.righto.com/2024/12/this-die-photo-of-pentium-shows.html){:target="_blank"}" (2024), which finds the mistake on the chip itself and has a timeline of the weeks around it. Microprocessor Report, "[The Upside of the Pentium Bug](https://www.cecs.uci.edu/~papers/mpr/MPR/EDITOR/0903ed.pdf){:target="_blank"}" (March 1995), on why the affair could end up helping Intel.

{% include ft-charts-script.html %}
