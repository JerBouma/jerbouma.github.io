---
title: "Intel's Pentium Bug: The Charge Passed, Margins Kept Falling"
date: 2028-06-13 15:00:00 +0200
last_modified_at: 2027-09-07
permalink: /articles/intel-pentium-bug-1994
excerpt: "In 1994 a professor found that Intel's newest chip got some divisions wrong. How Intel handled it hurt more than the flaw itself, and the bill hid a slower change in its accounts."
description: "The Pentium FDIV bug cost Intel $475 million in 1994 and its shares fell 13%. Profit hit a record one quarter later, but gross margin fell for another year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A division error that almost nobody would ever run into turned into one of the best-known product recalls in computing. It also showed how much a company's name depends on the way it talks to its customers."
cover:
  image: /assets/images/articles/intel-pentium-bug-1994/cover.jpg
  alt: "A microscope photo of the surface of a Pentium chip, with green, yellow, pink and blue blocks of circuits separated by fine lines."
  credit: "The circuits of an Intel Pentium (P54C, 100 MHz), cropped from a photo by Pauli Rautakorpi, 11 June 2013, CC BY 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Intel_Pentium_P54C_die.jpg"
  position: "50% 50%"
  creator: "Pauli Rautakorpi"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

In 1994 Intel made the processors inside most of the world's personal computers. Its newest processor, the Pentium, had come out the year before, and Intel had spent years on its Intel Inside advertisements so that buyers would ask for its chips by name. That autumn Thomas Nicely, a mathematics professor in Virginia who was studying prime numbers, noticed that his computations came out wrong on a Pentium and right on older machines. He called Intel's support line, got nowhere, and sent his findings to a group of people by email. From there the message spread over the online forums of the time, a trade journal picked it up early in November, and on 22 November CNN brought it to a far larger audience.[^shirriff]

What does a mistake like that cost a company whose name is its main asset? The bill turned out to be easier to pay than the weeks of bad news suggested, and the larger change in Intel's accounts had little to do with the bug. I follow the story through Intel's quarterly statements from 1993 to 1996, its share price and its own reports from that time.

## Intel Decided Who Needed a New Chip

Intel had known about the flaw since the early summer.[^wsj] Its engineers had found that a few entries were missing from a table the chip used to divide, which made it get the ninth or tenth digit of some answers wrong. Intel considered that harmless for nearly everyone, worked on a corrected version and said nothing in public. Once the story was out, it offered a replacement only to customers who could show that their work needed one, which meant that Intel's staff decided whether a buyer's computer was good enough.

Intel and IBM gave very different estimates of how often the error would show up. Intel said an ordinary user would run into the error once in many thousands of years, and IBM, which built computers with the Pentium, said someone working on spreadsheets might hit it every few weeks. Most analysts thought IBM's number was far too high, but on 12 December IBM stopped shipping its Pentium computers anyway. Investors had started to sell before that:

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

**Within four weeks Intel's shares lost about an eighth of their value, while the market as a whole hardly moved.** The value lost on the stock market was many times what the bug would cost Intel in the end. My reading is that investors worried less about the price of some replacement chips than about the name Intel had built with its advertisements. By then the flaw had also become a joke on the American talk shows.

## The Apology Came With a Bill

On 20 December Intel gave in. It offered a new chip to every owner who asked for one, with no questions and for as long as they had the computer. Andrew Grove, its chief executive, said that "an extremely minor technical problem has taken on a life of its own", and the company admitted that its earlier policy had seemed "arrogant and uncaring" to some people. "We apologize," it wrote.[^apology] The shares rose that day, and in the first weeks of January they were back above where they had been before CNN's report.

A month later, with its yearly results, Intel put a price on the affair: a charge of $475 million before tax, for the chips it would replace and the ones it would throw away.[^charge] The profit it made each quarter, with the part the charge took away:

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

**Without the charge, the last quarter of 1994 would have been the most profitable in Intel's history up to then.** The bad news didn't stop people from buying, either. Revenue kept rising through those weeks, and Intel shipped about twice as many Pentiums as in the quarter before. One quarter later Intel earned more than ever, and the charge was never repeated. For a company of Intel's size, one quarter could carry a bill like this.

## Most Owners Kept the Flawed Chip

What did the $475 million pay for? About half of it went on chips that had never been sold. When Intel switched to the corrected version it had a large stock of flawed Pentiums in its warehouses, and those were written off.

The other half was for replacements, and far fewer people asked for one than had been expected. The Wall Street Journal looked into it in the spring of 1995. Home users owned most of the flawed computers, and hardly any of them had asked for a new chip. Large companies returned about a quarter of theirs. **In total fewer than one in ten flawed chips came back.**[^wsj] Intel never published its own count, and some estimates were higher. The Microprocessor Report expected about three times as many returns, although it also noted that home users were unlikely to take the trouble.[^mpr]

The newspaper's own conclusion was that it had been Intel's attitude, more than the defect, that had bothered people. Once they knew they could get a new chip, most of them left the old one where it was. Intel could probably have achieved the same in November, at far less cost to its name.

Johnson & Johnson is a useful comparison, because it [recalled its Tylenol capsules within days in 1982](/articles/tylenol-recall-1982), after seven people had died from capsules that someone had poisoned. The Pentium hurt nobody, and Intel was probably right that it was a small technical problem. Its customers still saw a company that wanted to decide for them what they could live with.

## The Margin Fell Further Without Any Bug

The profit figures make it look as if everything was back to normal in 1995. Intel's gross margin, the part of revenue that is left after the cost of making the product, tells a different story. In 1993 Intel kept almost two thirds of every dollar of sales, and the margin was already slipping before anyone had heard of Nicely:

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

**The charge explains only part of the fall in 1994, and even with the charge left out the margin was lower still a year later.** Intel itself pointed to the start-up costs of new factories, the rapid move to the Pentium and fast growth in motherboards, which earn less than processors.[^annual] That was the price of selling a new chip in large numbers, and it had little to do with the bug. Comparing the yearly figures even made 1995 look stable, because 1994 contains the charge and 1995 doesn't. The margin only turned up again in 1996, and by the end of that year Intel sold about three times as much as at the start of 1993.

The longer series puts the bug in its place. Intel's gross margin peaked in 2010, when it kept about two thirds of its sales again. In 2025 it kept only about a third, which is lower than in the quarter that carried the whole cost of the Pentium.

## Then and Now: Samsung's Chips Paid for the Note 7

In September 2016 Samsung Electronics recalled the Galaxy Note 7, its newest large phone, because the batteries could catch fire. Some of the replacement phones caught fire as well, and on 11 October Samsung stopped making the phone for good.[^samsung] Where Intel could repair its product, Samsung had to take its phone off the market. Its phone business went from one of its two main sources of profit to almost nothing in a single quarter:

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

**Three quarters after the recall the phones earned about as much as before, and by then the chips earned twice as much as the phones.** Demand for memory chips was strong in those years, and the shares were back at their old level within about seven weeks. By the end of 2017 they were about half higher than before the phone was ended, against a fifth for the Korean market as a whole. In both cases demand was strong enough to cover the bill within a quarter or two, at Intel from the same product and at Samsung from another division.

After a charge like this I would do two sums. The first compares the charge after tax with the fall in market value, because a large gap suggests that investors worry about the company's name as well. The second compares the margin, with the charge taken out, with that of the quarters before and after it. At Intel the first sum showed a fall that turned out to be far too large, and the second showed a decline that the recall had covered up. These are two companies with strong demand, so I wouldn't assume that a recall passes this quickly when sales are flat.

[^shirriff]: [Ken Shirriff, Intel's $475 million error: the silicon behind the Pentium division bug, December 2024](https://www.righto.com/2024/12/this-die-photo-of-pentium-shows.html){:target="_blank"}
[^wsj]: [The Wall Street Journal, Despite Furor, Most Keep Their Pentium Chips, 13 April 1995](https://sites.pitt.edu/~mitnick/EBEweb/Pentiumkeep95.html){:target="_blank"}
[^apology]: [Intel, press release of 20 December 1994](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-94-000018/EX-99.txt){:target="_blank"}
[^charge]: [Intel, press release of 17 January 1995](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-95-000001/EX-99.txt){:target="_blank"}
[^annual]: [Intel, annual report for 1994](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-95-000004/EX-13.txt){:target="_blank"}
[^mpr]: [Microprocessor Report, January 1995](https://www.cecs.uci.edu/~papers/mpr/MPR/MSB/0901msb.pdf){:target="_blank"}
[^samsung]: [Fortune, timeline of the Galaxy Note 7 recall, 11 October 2016](https://fortune.com/2016/10/11/samsung-galaxy-note-7-timeline/){:target="_blank"}

### Data and method

**Source:** Intel's share price and statements and Samsung's share price are from FinancialModelingPrep. The charge is in Intel's press release of [17 January 1995](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-95-000001/EX-99.txt){:target="_blank"} and the replacement policy in that of [20 December 1994](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-94-000018/EX-99.txt){:target="_blank"}. The figures for 1993, the closing prices of the time and the reasons for the lower margin are from Intel's annual reports for [1994](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-95-000004/EX-13.txt){:target="_blank"} and [1995](https://www.intc.com/filings-reports/all-sec-filings/content/0000050863-96-000002/EX-13.txt){:target="_blank"}. The number of chips returned, the stock of flawed chips and IBM's estimate are from [The Wall Street Journal](https://sites.pitt.edu/~mitnick/EBEweb/Pentiumkeep95.html){:target="_blank"} (13 April 1995), and the higher estimate is from the [Microprocessor Report](https://www.cecs.uci.edu/~papers/mpr/MPR/MSB/0901msb.pdf){:target="_blank"} (January 1995). Samsung's figures are from its results for the quarters of 2016 ([second](https://news.samsung.com/global/samsung-electronics-announces-2016-second-quarter-results){:target="_blank"} and [third](https://news.samsung.com/global/samsung-electronics-announces-third-quarter-results-2016){:target="_blank"}) and [2017](https://news.samsung.com/global/samsung-electronics-announces-fourth-quarter-and-fy-2017-results){:target="_blank"}, its [revised estimate](https://news.samsung.com/global/samsung-electronics-announces-earnings-guidance-for-q3-2016){:target="_blank"} of 12 October 2016 and its [statement](https://news.samsung.com/global/samsung-electronics-estimates-mid-3-trillion-won-negative-impact-for-q4-2016-and-q1-2017-due-to-galaxy-note7-discontinuation){:target="_blank"} of 14 October 2016. The recall is described by [Fortune](https://fortune.com/2016/10/11/samsung-galaxy-note-7-timeline/){:target="_blank"}.

**How the series is built:** the quarters are Intel's fiscal quarters, which end within a week of the calendar quarter. The database leaves depreciation out of the cost of sales before 1994, so the gross margin of 1993 comes from Intel's annual report. Share prices are adjusted for later splits.

**What I did to it:** Intel is set to 100 on 21 November 1994 and Samsung on 10 October 2016. The charge after tax uses Intel's tax rate of 36.5% for 1994. The lost market value is the difference between the two closing prices of the time, times the 413 million shares at the end of 1994. The margin without the charge adds $475 million to the gross profit.

**Limits:** Intel booked a small part of the charge as lower revenue and didn't say how much, so the margin without the charge is slightly off. The share of chips that came back is an estimate by a newspaper. The share price shows when investors changed their minds, and the link with the news of those days is my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same prices and statements. The figures for 1993 and the profit of Samsung's divisions are only in the companies' reports, and are written out in the code.

**Further reading:** Ken Shirriff, "[Intel's $475 million error: the silicon behind the Pentium division bug](https://www.righto.com/2024/12/this-die-photo-of-pentium-shows.html){:target="_blank"}" (2024), which finds the mistake on the chip itself and has a timeline of the weeks around it. Microprocessor Report, "[The Upside of the Pentium Bug](https://www.cecs.uci.edu/~papers/mpr/MPR/EDITOR/0903ed.pdf){:target="_blank"}" (March 1995), on why the affair could end up helping Intel.

{% include ft-charts-script.html %}
