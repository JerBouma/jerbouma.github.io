---
title: "Boeing's 737 MAX Grounding: Five Years Without a Profit"
seo_title: "Boeing 737 MAX Grounding: What It Did to Boeing's Finances"
date: 2027-04-20 15:00:00 +0200
last_modified_at: 2027-04-20
permalink: /articles/boeing-737-max-grounding
excerpt: "Boeing made an operating profit of $12.0 billion in 2018 and an operating loss of $12.8 billion in 2020, after two 737 MAX crashes grounded its best-selling plane for 20 months. It made a net loss in every year from 2019 to 2023."
description: "The 737 MAX grounding in numbers: Boeing went from a $12.0 billion operating profit in 2018 to five years of losses, and its debt rose from $13.9 billion to $63.9 billion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Two crashes five months apart grounded Boeing's best-selling plane. The company had spent its cash on its own shares, so it paid for the grounding with debt."
key_points:
  - "Boeing's operating income went from a profit of $12.0 billion in 2018 to a loss of $12.8 billion in 2020, and it made a net loss in every year from 2019 to 2023."
  - "Total debt rose from $13.9 billion at the end of 2018 to $63.9 billion at the end of 2020, after Boeing had spent $43.4 billion on buybacks from 2013 to 2019, more than its net income of those years."
  - "At the end of 2023 Boeing's shares were 38.3% below 8 March 2019 and Airbus, which went through the same pandemic, was 25.3% higher, although Boeing's losses after 2020 also include problems on the 777X and 787."
cover:
  image: /assets/images/articles/boeing-737-max-grounding/cover.jpg
  alt: "A long row of grounded Boeing 737 MAX airliners in different airline colours parked beside a runway at Paine Field under a sky full of clouds."
  credit: "Grounded Boeing 737 MAX airplanes at Paine Field, SounderBruce, June 2019, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Grounded_Boeing_737_MAX_airplanes_at_Paine_Field,_2019_-_01.jpg"
  position: "50% 62%"
  creator: "SounderBruce"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

Boeing made an operating profit of $12.0 billion in 2018, on revenue of $101.1 billion. Two years later it made an operating loss of $12.8 billion, and it did not make a net profit again in any year up to and including 2023.

What did the 737 MAX grounding do to Boeing? It took away most of its deliveries for almost two years, and with them the cash it needed to run. Boeing had spent more than its whole profit of the years before on buying back its own shares, so the gap was filled with debt: total debt rose from $13.9 billion at the end of 2018 to $63.9 billion two years later. For me, the grounding shows what happens when a company that returns all its cash loses its main product. I follow Boeing through its daily share price against the S&P 500 and Airbus from 2018 to 2023, its annual statements for 2015 to 2025, and its own filings and the reports of regulators and prosecutors of those years.

## The Market Looked Past the First Crash

On 29 October 2018 Lion Air flight 610, a 737 MAX 8, crashed into the Java Sea shortly after take-off from Jakarta, killing all 189 people on board. Boeing's shares fell 6.6% that day. Four months later, on 1 March 2019, they closed at a record $440.62. Then on Sunday 10 March Ethiopian Airlines flight 302, also a MAX 8, crashed shortly after leaving Addis Ababa and all 157 people on board died. Boeing's share price against the S&P 500 from October 2018 to the end of 2019, both set to 100 on the Friday before the second crash:

{% capture code_crashes %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-10-01", end_date="2019-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 8 March 2019, the last close before the Ethiopian Airlines crash of Sunday 10 March
rebased = prices / prices.loc["2019-03-08"] * 100
rebased["Boeing divided by the S&P 500"] = rebased["BA"] / rebased["Benchmark"] * 100

lion_air_day = prices["BA"].loc["2018-10-29"] / prices["BA"].loc["2018-10-26"] - 1
first_two_days = prices["BA"].loc["2019-03-12"] / prices["BA"].loc["2019-03-08"] - 1
lowest_in_2019 = rebased["BA"].loc["2019-03-08":].agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="max-crashes" src="/assets/data/article-charts.json" label="Share price of Boeing and the S&P 500, daily closing prices with 8 March 2019 set to 100, October 2018 to December 2019, and Boeing divided by the index" code=code_crashes mcp="What were the daily closing prices of Boeing (BA) and the S&P 500 (^GSPC) from 1 October 2018 to 31 December 2019, how much did Boeing fall on 29 October 2018 and in the two trading days after 8 March 2019, and where was it at the end of 2019?" %}

**Boeing's shares lost 11.2% in the two trading days after the second crash, and ended 2019 22.9% below 8 March while the S&P 500 was 17.8% higher.** A second crash of a new plane within five months pointed at the plane itself. Regulators in other countries grounded the plane in the days after, and the US Federal Aviation Administration (FAA) followed on 13 March. Investigators linked both crashes to MCAS, a flight control system that could push the nose down on the reading of one angle-of-attack sensor.

The first crash had looked like a problem that a software fix and better training would solve, and the price says the market believed that. After the second one, the question became how long the plane would stay on the ground. Boeing kept building MAXs through 2019 and parked them, expecting the plane to fly again within months. The lowest close of 2019 came on 14 August, 24.2% below 8 March. On 16 December, with about 400 new planes in storage, Boeing said it would stop production from January 2020, and a week later its chief executive, Dennis Muilenburg, resigned.

## Revenue Fell by $43 Billion in Two Years

A plane maker earns most of its money when it delivers a plane, because airlines pay the bulk of the price on delivery. With the MAX on the ground, Boeing delivered 380 commercial planes in 2019, against 806 in 2018. Boeing's revenue and operating income from 2015 to 2023, and in the third tab up to 2025:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income"], "2015":"2025"] / 1e9

# the first two tabs stop at 2023, the third runs to 2025
grounding_years = income.loc[:, "2015":"2023"]
operating_margin = grounding_years.loc["Operating Income"] / grounding_years.loc["Revenue"]
net_income_2019_to_2023 = income.loc["Net Income", "2019":"2023"].sum()
```
{% endcapture %}
{% include ft-chart.html id="max-income" src="/assets/data/article-charts.json" label="Revenue and operating income of Boeing per year in billions of US dollars, and operating income as a share of revenue, 2015 to 2023, and revenue and operating income to 2025" code=code_income mcp="What were the revenue, operating income and net income of Boeing (BA) in each year from 2015 to 2025, and what was its operating margin in each year?" %}

**Revenue fell from $101.1 billion in 2018 to $58.2 billion in 2020, and operating income from a profit of $12.0 billion to a loss of $12.8 billion.** Part of the fall in 2019 was the grounding's direct bill. On 18 July 2019 Boeing announced a charge of $4.9 billion after tax for compensation to airlines, booked as a $5.6 billion reduction of revenue, and it added $2.6 billion before tax to that in the fourth quarter. Next to that, the planes it kept building cost more per plane at the lower rate, and those extra costs went through the accounts too. The operating margin went from 11.9% in 2018 to minus 2.6% in 2019.

The year 2020 is harder to read, because the Covid-19 pandemic emptied the airports from March and airlines took far fewer new planes of any type. Boeing delivered 157 commercial planes that year. The losses from 2020 also include charges on the 777X, $6.5 billion before tax in the fourth quarter of 2020 alone, and on the 787, whose deliveries were held up for most of 2021 and 2022 by quality problems. From 2019 to 2023 Boeing's net losses added up to $23.9 billion.

The losses went on in 2024, with an operating loss of $10.7 billion. In 2025 Boeing made an operating profit of $4.3 billion on revenue of $89.5 billion, which was still below that of 2018. However, that profit includes a gain of $9.6 billion on the sale of its Digital Aviation Solutions business, so without the sale it would have been another loss.

## The Buybacks Left No Cushion

The grounding hit a company that had been returning more cash than it earned. Total debt, cash and shareholders' equity at the end of each year, and the cash that came in from operations against the cash that went to shareholders:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2023-12-31", enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement()
balance = balance.loc[["Total Debt", "Cash and Short Term Investments", "Total Shareholder Equity"], "2015":"2023"] / 1e9

cash_flow = toolkit.get_cash_flow_statement()
cash_flow = cash_flow.loc[["Cash Flow from Operations", "Common Stock Purchased", "Dividends Paid", "Net Debt Issued"], "2013":"2023"] / 1e9

buybacks_2013_to_2019 = -cash_flow.loc["Common Stock Purchased", "2013":"2019"].sum()
dividends_2013_to_2019 = -cash_flow.loc["Dividends Paid", "2013":"2019"].sum()
```
{% endcapture %}
{% include ft-chart.html id="max-debt" src="/assets/data/article-charts.json" label="Total debt, cash and short-term investments and shareholders' equity of Boeing at the end of each year, and cash from operations, buybacks and dividends and net borrowing per year, in billions of US dollars, 2015 to 2023" code=code_debt mcp="What were the total debt, cash and short term investments and total shareholder equity of Boeing (BA) at the end of each year from 2015 to 2023, and its cash flow from operations, common stock purchased, dividends paid and net debt issued in each year from 2013 to 2023?" %}

**Total debt rose from $13.9 billion at the end of 2018 to $63.9 billion at the end of 2020.** From 2013 to 2019 Boeing spent $43.4 billion on its own shares and $20.8 billion on dividends, against a net income of $38.5 billion over the same seven years. The number of shares fell from about 760 million to 568 million. Shareholders' equity on the balance sheet was $0.3 billion at the end of 2018, and turned negative a year later, when the losses of 2019 came off it.

So when the cash stopped coming in, Boeing had to borrow. Cash from operations went from $15.3 billion in 2018 to minus $2.5 billion in 2019 and minus $18.4 billion in 2020. Boeing had paused its buybacks in April 2019. It borrowed $13.2 billion net that year, stopped the dividend on 20 March 2020, and on 30 April 2020 agreed to sell $25 billion of bonds, after which it said it did not plan to seek money from the US government. That borrowing also showed up in Boeing's interest expense, which went from $0.5 billion in 2018 to $2.2 billion in 2020 and stayed above $2.4 billion a year up to 2023.

## The Shares Did Not Come Back When the Plane Did

The FAA cleared the MAX to fly again on 18 November 2020, 20 months after it had grounded it. That day Boeing's shares were 51.9% below 8 March 2019. Airbus, Boeing's main competitor in passenger jets, went through the same pandemic, which makes it the natural control for what the grounding did on its own. Boeing, Airbus and the S&P 500 from 2018 to the end of 2023:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BA", "AIR.PA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-02", end_date="2023-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# all three set to 100 on 8 March 2019, the last close before the second crash; Airbus stays in euros
rebased = prices / prices.loc["2019-03-08"] * 100

on_the_ungrounding = rebased.loc["2020-11-18"]
end_of_2023 = rebased.loc["2023-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="max-years" src="/assets/data/article-charts.json" label="Share price of Boeing, Airbus and the S&P 500, weekly closing prices with 8 March 2019 set to 100, January 2018 to December 2023" code=code_years mcp="What were the weekly closing prices of Boeing (BA), Airbus in Paris (AIR.PA) and the S&P 500 (^GSPC) from January 2018 to 29 December 2023, and how far were they above or below their close of 8 March 2019 on 18 November 2020 and on 29 December 2023?" %}

**At the end of 2023 Boeing's shares were 38.3% below 8 March 2019, while Airbus was 25.3% higher and the S&P 500 73.9% higher.** Both plane makers fell hard in the spring of 2020. On 20 March Boeing closed 77.5% below its level before the second crash and Airbus 42.8% below. After that the lines split. Airbus kept delivering its A320neo, the direct competitor of the MAX, and was back above its level of March 2019 in June 2021. Boeing never got there in these five years: its best week after the spring of 2020, in March 2021, still left it 36.3% below.

My reading is that the gap with Airbus, about 64 points of the rebased index, is what the market charged for the grounding and everything that came with it, from the lost deliveries and the extra debt to the lost trust of airlines and regulators. The prices only show that there is a gap and can't tell what caused it, and the Airbus line in euros leaves out the currency. On 7 January 2021 Boeing agreed to pay more than $2.5 billion under a deferred prosecution agreement with the US Department of Justice, on a charge that it had conspired to defraud the FAA over MCAS. Most of it, $1.77 billion, went to airlines, and $500 million to a fund for the families of the victims.

## Then and Now: RTX Could Put a Number on Its Engine Recall

On 25 July 2023 RTX, the owner of the engine maker Pratt & Whitney, said with its quarterly results that a rare flaw in powder metal used in some engine parts meant a large part of the geared turbofan engines on Airbus A320neo planes had to come off the wing for inspection within nine to twelve months. As with the MAX, the planes affected were sold, flying and then parked, and the maker had to compensate the airlines. RTX's shares against the S&P 500, and its profit from 2021 to 2024:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["RTX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-04", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 24 July 2023, the last close before RTX reported the problem on 25 July
rebased = prices.loc["2023-07-03":] / prices.loc["2023-07-24"] * 100
lowest = rebased["RTX"].agg(["min", "idxmin"])
end_of_2024 = rebased.loc["2024-12-31"]

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income"], "2021":"2024"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="max-then-now" src="/assets/data/article-charts.json" label="Share price of RTX and the S&P 500, daily closing prices with 24 July 2023 set to 100, July 2023 to December 2024, and operating income and net income of RTX per year in billions of US dollars, 2021 to 2024" code=code_then_now mcp="What were the daily closing prices of RTX (RTX) and the S&P 500 (^GSPC) from 3 July 2023 to 31 December 2024, how far below its close of 24 July 2023 did RTX close at its lowest, and what were its revenue, operating income and net income in each year from 2021 to 2024?" %}

**RTX's shares fell 10.2% on 25 July 2023 and closed 28.5% below their level of the day before at their lowest, on 5 October 2023.** On 11 September RTX gave the size of the problem: 600 to 700 engines to be removed for inspection from 2023 to 2026, and a charge of about $3 billion before tax in the third quarter, its share after its partners in the engine. The shares lost another 7.9% that day. Operating income fell to $3.6 billion in 2023, from $5.5 billion in 2022, and recovered to $6.5 billion in 2024. The shares were back above their level of 24 July 2023 on 27 March 2024 and ended 2024 19.3% higher, against 29.1% for the S&P 500.

The difference with Boeing was the size of the bill against the business and the fact that it could be counted. RTX's charge came to about half a year of its operating income, it kept selling engines and parts, and within seven weeks it gave the market a number of engines and a cost. Boeing's bill had no end date for 20 months, it hit its main source of cash, and it came after years in which the cash had gone to shareholders. Based on these two cases, after a recall like this I would look at how many years of profit the first charge stands for and whether the company can put a number of units and a time frame on the problem. I would also check how much debt the balance sheet can take before it is solved, although none of this says what the shares are worth.

I wrote about another bill with no upper limit in [how Deepwater Horizon took half of BP's market value in ten weeks](/articles/bp-deepwater-horizon-2010).

### Data and method

**Source:** the daily closing prices of Boeing, RTX and the S&P 500 in New York and of Airbus in Paris, and the annual statements of Boeing for 2013 to 2025 and of RTX for 2021 to 2024, all from FinancialModelingPrep. The crash dates and tolls and the deferred prosecution agreement are from the [Department of Justice release of 7 January 2021](https://www.justice.gov/archives/opa/pr/boeing-charged-737-max-fraud-conspiracy-and-agrees-pay-over-25-billion){:target="_blank"}, the grounding from the [FAA's emergency order of 13 March 2019](https://www.federalregister.gov/documents/2019/03/18/2019-05067/operators-of-boeing-company-model-737-8-and-boeing-company-model-737-9-airplanes-emergency-order-of){:target="_blank"} and its end from the [rescission of 18 November 2020](https://www.federalregister.gov/documents/2020/11/20/2020-25864/operators-of-boeing-company-model-737-8-and-boeing-company-model-737-9-airplanes-rescission-of){:target="_blank"}. Boeing's own figures come from its filings with the SEC: the [charge of 18 July 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292719000053/a201907jul18exhibit991.htm){:target="_blank"}, the [production stop of 16 December 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292719000083/exhibit991.htm){:target="_blank"}, the [change of chief executive of 23 December 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292719000088/exhibit991.htm){:target="_blank"}, the [results for 2019](https://www.sec.gov/Archives/edgar/data/12927/000119312520017662/d856652dex991.htm){:target="_blank"} (deliveries and the charge of the fourth quarter), the [annual report for 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292720000014/a201912dec3110k.htm){:target="_blank"} (the buyback pause), the [dividend stop of 20 March 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292720000030/exhibit991.htm){:target="_blank"}, the [bond sale](https://www.sec.gov/Archives/edgar/data/12927/000119312520132533/d911707d8k.htm){:target="_blank"} and the [results for 2020](https://www.sec.gov/Archives/edgar/data/12927/000119312521018429/d117509dex991.htm){:target="_blank"} (deliveries and the 777X charge). Boeing's comment on government money is from its [statement of 30 April 2020](https://boeing.mediaroom.com/news-releases-statements?item=130676){:target="_blank"}, and the gain on the sale of 2025 from its [results of 27 January 2026](https://boeing.mediaroom.com/2026-01-27-Boeing-Reports-Fourth-Quarter-Results){:target="_blank"}. RTX's figures are from its [results of 25 July 2023](https://www.sec.gov/Archives/edgar/data/101829/000010182923000030/a2023-07x258xkerexhibit991.htm){:target="_blank"}, its [update of 11 September 2023](https://www.sec.gov/Archives/edgar/data/101829/000089882223000025/rtx991-91123.htm){:target="_blank"} and its [report for the third quarter of 2023](https://www.sec.gov/Archives/edgar/data/101829/000010182923000037/rtx-20230930.htm){:target="_blank"}.

**How the series is built:** the share prices are adjusted for splits and leave dividends out. Boeing and RTX report in US dollars per calendar year. Airbus trades in euros, and its line is shown in euros.

**What I did to it:** each set of lines is set to 100 on the last close before the event, which is 8 March 2019 for Boeing and Airbus and 24 July 2023 for RTX. The ratio to the index is the rebased line of Boeing divided by the rebased index, times 100. The Airbus prices are taken on the trading days of New York, with the last price in Paris carried over on days the Paris market was closed. Buybacks and dividends are the cash amounts in the cash flow statement; operating margin is operating income divided by revenue.

**Limits:** the costs of the grounding are not a line of their own in these statements, and the losses of 2020 to 2023 mix the grounding with the pandemic and the problems of other programmes, so the charges I name are Boeing's and RTX's own figures. The price lines leave out dividends, which Boeing stopped in 2020. The reasons I give for the moves of the share prices are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** National Transportation Safety Board, "[Assumptions Used in the Safety Assessment Process and the Effects of Multiple Alerts and Indications on Pilot Performance](https://www.ntsb.gov/investigations/AccidentReports/Reports/ASR1901.pdf){:target="_blank"}" (safety recommendation report ASR-19-01, 19 September 2019), on how MCAS was assessed. Federal Aviation Administration, "[Summary of the FAA's Review of the Boeing 737 MAX](https://www.faa.gov/sites/faa.gov/files/2022-08/737_RTS_Summary.pdf){:target="_blank"}" (18 November 2020), on the changes required before the plane could fly again. US Department of Justice, "[Boeing Charged with 737 Max Fraud Conspiracy and Agrees to Pay over $2.5 Billion](https://www.justice.gov/archives/opa/pr/boeing-charged-737-max-fraud-conspiracy-and-agrees-pay-over-25-billion){:target="_blank"}" (7 January 2021).

{% include ft-charts-script.html %}
