---
title: "Boeing's 737 MAX Grounding: Five Years Without a Profit"
seo_title: "Boeing 737 MAX Grounding: What It Did to Boeing's Finances"
date: 2027-04-20 15:00:00 +0200
last_modified_at: 2027-04-20
permalink: /articles/boeing-737-max-grounding
excerpt: "Two new Boeing planes crashed within five months, and the company's best-selling model was kept on the ground for twenty months. When it was allowed to fly again, Boeing was deep in debt and still losing money."
description: "The 737 MAX grounding in numbers: Boeing went from a $12.0 billion operating profit in 2018 to five years of losses, and its debt rose from $13.9 billion to $63.9 billion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Boeing needed a new version of its most popular plane, and it needed it soon. Two crashes later, airlines around the world had to leave it parked."
cover:
  image: /assets/images/articles/boeing-737-max-grounding/cover.jpg
  alt: "A long row of grounded Boeing 737 MAX airliners in different airline colours parked beside a runway at Paine Field under a sky full of clouds."
  credit: "Grounded Boeing 737 MAX airplanes at Paine Field, SounderBruce, June 2019, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Grounded_Boeing_737_MAX_airplanes_at_Paine_Field,_2019_-_01.jpg"
  position: "50% 62%"
  creator: "SounderBruce"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the summer of 2011 American Airlines placed what it called [the largest aircraft order in history](https://www.industryweek.com/global-economy/american-airlines-upgrade-fleet-boeing-and-airbus-jets){:target="_blank"}, and more than half of it went to Airbus. The European plane maker was putting new, more economical engines on its A320, and airlines wanted them. Boeing was [still debating](https://www.heraldnet.com/business/american-orders-460-jets-including-re-engined-boeing-737){:target="_blank"} whether to answer with a completely new aircraft or with new engines on the 737, a design from the 1960s. The order settled it, and a few weeks later the board [approved](https://boeing.mediaroom.com/2011-08-30-Boeing-Launches-737-New-Engine-Family-with-Commitments-for-496-Airplanes-from-Five-Airlines){:target="_blank"} the plane that became the 737 MAX.

It entered service in 2017 and sold very well. This is the story of how that plane came to be grounded all over the world, and of why a company as large as Boeing had so little to fall back on when it happened.

## The System Pilots Had Not Been Told About

The MAX had a piece of software called MCAS, which could push the nose of the plane down by itself when a sensor said it was pointing too high. A committee of the US House of Representatives later spent a year and a half on how the plane was made. It [described](https://democrats-transportation.house.gov/news/press-releases/after-18-month-investigation-chairs-defazio-and-larsen-release-final-committee-report-on-boeing-737-max){:target="_blank"} a company under great pressure to keep up with Airbus, which cut costs and guarded the schedule. Boeing counted on pilots to step in if the software went wrong, while most of them did not know it was there.

In late October 2018 a MAX of the Indonesian airline Lion Air crashed into the Java Sea shortly after leaving Jakarta, and all 189 people on board died. Boeing [sent out a bulletin](https://www.cnbc.com/2019/10/29/boeing-tells-lawmakers-that-safety-assessments-of-737-max-fell-short.html){:target="_blank"} reminding pilots what to do in such a situation and started work on a software fix. The planes kept flying. In March 2019 a MAX of Ethiopian Airlines went down minutes after take-off from Addis Ababa, with 157 people on board, and again nobody survived. Boeing's share price around the two crashes, next to the S&P 500, the index of the large American companies:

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

**Between the two crashes Boeing's shares had climbed to a record.**

Investors seem to have treated the first crash as a problem that would be repaired. The second one, less than five months later, pointed at the plane itself, and on both flights MCAS turned out to have acted on [wrong readings from a faulty sensor](https://www.cnbc.com/2019/10/29/boeing-tells-lawmakers-that-safety-assessments-of-737-max-fell-short.html){:target="_blank"}. China told its airlines to [stop flying the MAX](https://www.aljazeera.com/news/2019/03/11/china-ethiopia-indonesia-ground-boeing-737-max-8-after-crash/){:target="_blank"} the next day and other countries followed. The American regulator, the Federal Aviation Administration (FAA), waited until wreckage and satellite data [showed similarities](https://www.federalregister.gov/documents/2019/03/18/2019-05067/operators-of-boeing-company-model-737-8-and-boeing-company-model-737-9-airplanes-emergency-order-of){:target="_blank"} between the two flights, and then grounded it as well.

## Boeing Kept Building a Plane Nobody Could Fly

In July 2019, four months into the grounding, Boeing still expected regulators to [let the MAX fly again that same autumn](https://www.sec.gov/Archives/edgar/data/12927/000001292719000053/a201907jul18exhibit991.htm){:target="_blank"}, so it kept the production line running and parked the finished planes. That is expensive, because airlines pay most of the price of a plane when it is delivered, and these could not be delivered. Meanwhile the airlines that had to cancel flights wanted to be compensated.

When Boeing's chief executive, Dennis Muilenburg, appeared before the Senate in the autumn, relatives of the people who had died sat in the room and [held up large photographs](https://www.cnbc.com/2019/10/29/boeing-tells-lawmakers-that-safety-assessments-of-737-max-fell-short.html){:target="_blank"} of them. Asked whether the safety assumptions behind the plane had been wrong, the chief engineer of Boeing's passenger plane business answered: "In hindsight, yes." In December, with [hundreds of finished planes in storage](https://www.sec.gov/Archives/edgar/data/12927/000001292719000083/exhibit991.htm){:target="_blank"}, Boeing announced that it would stop production. A week later Muilenburg was gone, as the board wanted a new leader to [restore confidence](https://www.sec.gov/Archives/edgar/data/12927/000001292719000088/exhibit991.htm){:target="_blank"}. What those years did to Boeing's revenue and to the profit from its operations:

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

**Within two years more than 40% of Boeing's yearly revenue was gone.**

By then the MAX was no longer the only reason. The Covid-19 pandemic emptied the airports in the spring of 2020, and airlines that were fighting to survive had little use for new planes of any kind. Next to that, Boeing had expensive delays with the 777X, its new large jet, and quality problems that held up deliveries of the 787. The accounts don't separate the grounding from all of this, which makes it hard to say what it cost on its own.

The losses also lasted much longer than the grounding did. In January 2024 a panel came off a MAX of Alaska Airlines during a flight, and [investigators found](https://www.ntsb.gov/investigations/Pages/DCA24MA063.aspx){:target="_blank"} that Boeing had not made sure that bolts removed in the factory were put back. In 2025 Boeing reported an operating profit of $4.3 billion, its first since 2018. However, that year included an even larger one-off gain from [selling part of its digital business](https://boeing.mediaroom.com/2026-01-27-Boeing-Reports-Fourth-Quarter-Results){:target="_blank"}, so without the sale it would have been another loss.

## The Good Years Had Gone to Shareholders

Why did this hurt such a large company so badly? In the years before the crashes Boeing was doing very well, and it passed the money on. It bought back its own shares, which leaves fewer shares to divide the profit over, and it paid a generous dividend. As long as planes left the factory, there was always new cash coming in. Boeing's debt, cash and own capital, and where its cash went:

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

**From 2013 to 2019 Boeing spent more on buying its own shares than it made in profit.**

When the cash stopped, there was little in reserve and Boeing had to borrow. It paused the buybacks a few weeks after the second crash and kept paying the dividend until the pandemic arrived. Then, in the spring of 2020, it sold $25 billion of bonds in one go, after which it said it [did not plan to ask the government for money](https://boeing.mediaroom.com/news-releases-statements?item=130676){:target="_blank"}. That kept the company running, and it also meant that at the end of 2020, with the MAX only just allowed to fly again, Boeing had more than four times the debt it had before the grounding and the interest to pay on it.

I think a company that depends this much on one product takes quite a risk when it gives away everything that product earns, and in the good years there is little in the profit figures that shows it.

## The Plane Came Back Before the Trust Did

In November 2020 the FAA [cleared the MAX to fly again](https://www.federalregister.gov/documents/2020/11/20/2020-25864/operators-of-boeing-company-model-737-8-and-boeing-company-model-737-9-airplanes-rescission-of){:target="_blank"}, with changed software and new training for pilots. The Brazilian airline Gol was [the first to carry passengers](https://skift.com/2020/12/09/all-eyes-on-gol-as-brazilian-airline-is-first-to-put-737-max-back-into-service){:target="_blank"} with it a few weeks later. Airbus makes a useful comparison here, since it competes for the same airlines and lived through the same pandemic, without a grounded plane. The shares of both companies and the S&P 500:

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

**At the end of 2023 Airbus shares stood a quarter higher than before the second crash, and those of Boeing more than a third lower.**

Both fell hard when the pandemic began, and only Airbus made up for it in these years. My reading is that much of the gap comes from the grounding and what it brought with it, such as the debt and the doubts of airlines and regulators. Share prices can't prove that, and Boeing's troubles with its other planes are in there too.

The courts needed even longer. In January 2021 Boeing agreed to [pay billions of dollars](https://www.justice.gov/archives/opa/pr/boeing-charged-737-max-fraud-conspiracy-and-agrees-pay-over-25-billion){:target="_blank"}, most of it to airlines, to settle a charge that it had deceived the FAA about MCAS. Prosecutors later said that Boeing [had not kept to that agreement](https://www.npr.org/2025/11/07/nx-s1-5601593/boeing-737-max-crashes){:target="_blank"}, and the case came back. It ended in November 2025, when a judge [dismissed the charge](https://www.pbs.org/newshour/nation/boeing-wont-face-criminal-charge-over-737-max-crashes-that-killed-hundreds){:target="_blank"} as part of a new deal, although he [doubted](https://www.flightglobal.com/airframers/why-us-judge-dismissed-boeing-737-max-fraud-case-despite-safety-concerns/165204.article){:target="_blank"} that it served the public and many of the families had opposed it.

## Then and Now: RTX Could Say What Its Problem Would Cost

In the summer of 2023 it was Airbus customers who had to park their planes. RTX, the owner of the engine maker Pratt & Whitney, [reported](https://www.sec.gov/Archives/edgar/data/101829/000010182923000030/a2023-07x258xkerexhibit991.htm){:target="_blank"} a rare flaw in the powdered metal used for some engine parts, in engines that power the A320neo. A large part of those engines had to be taken off the wing and inspected much earlier than planned. The American budget airline Spirit [expected to miss](https://www.industryweek.com/operations/article/21271626/pratt-whitney-engine-issue-adds-to-airline-challenges){:target="_blank"} part of its fleet for most of the next year, and as with the MAX, the maker had to pay for that. RTX's shares and its profit:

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

**RTX's shares lost more than a quarter of their value, and needed about eight months to make that up.**

The difference, I think, is that this bill could be counted. Within seven weeks RTX [told investors](https://www.sec.gov/Archives/edgar/data/101829/000089882223000025/rtx991-91123.htm){:target="_blank"} how many engines were involved, until when the work would last and what it would cost, which was about half a year of its operating profit. In the meantime it kept selling engines and parts. Boeing could give no such answer, since the date on which the MAX would return was up to the regulators and kept moving.

So after a recall like these I would first look at whether the company can put a number and an end date on the problem, and then at how much debt it can carry until it is solved. These are only two cases, and neither says what the shares are worth. BP faced another bill without an upper limit, which I wrote about in [the story of Deepwater Horizon](/articles/bp-deepwater-horizon-2010).

### Data and method

**Source:** the daily closing prices of Boeing, RTX and the S&P 500 in New York and of Airbus in Paris, and the annual statements of Boeing for 2013 to 2025 and of RTX for 2021 to 2024, all from FinancialModelingPrep. The crash dates and tolls and the deferred prosecution agreement are from the [Department of Justice release of 7 January 2021](https://www.justice.gov/archives/opa/pr/boeing-charged-737-max-fraud-conspiracy-and-agrees-pay-over-25-billion){:target="_blank"}, the grounding from the [FAA's emergency order of 13 March 2019](https://www.federalregister.gov/documents/2019/03/18/2019-05067/operators-of-boeing-company-model-737-8-and-boeing-company-model-737-9-airplanes-emergency-order-of){:target="_blank"} and its end from the [rescission of 18 November 2020](https://www.federalregister.gov/documents/2020/11/20/2020-25864/operators-of-boeing-company-model-737-8-and-boeing-company-model-737-9-airplanes-rescission-of){:target="_blank"}. Boeing's own figures come from its filings with the SEC: the [charge of 18 July 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292719000053/a201907jul18exhibit991.htm){:target="_blank"}, the [production stop of 16 December 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292719000083/exhibit991.htm){:target="_blank"}, the [change of chief executive of 23 December 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292719000088/exhibit991.htm){:target="_blank"}, the [results for 2019](https://www.sec.gov/Archives/edgar/data/12927/000119312520017662/d856652dex991.htm){:target="_blank"} (deliveries and the charge of the fourth quarter), the [annual report for 2019](https://www.sec.gov/Archives/edgar/data/12927/000001292720000014/a201912dec3110k.htm){:target="_blank"} (the buyback pause), the [dividend stop of 20 March 2020](https://www.sec.gov/Archives/edgar/data/12927/000001292720000030/exhibit991.htm){:target="_blank"}, the [bond sale](https://www.sec.gov/Archives/edgar/data/12927/000119312520132533/d911707d8k.htm){:target="_blank"} and the [results for 2020](https://www.sec.gov/Archives/edgar/data/12927/000119312521018429/d117509dex991.htm){:target="_blank"} (deliveries and the 777X charge). Boeing's comment on government money is from its [statement of 30 April 2020](https://boeing.mediaroom.com/news-releases-statements?item=130676){:target="_blank"}, and the gain on the sale of 2025 from its [results of 27 January 2026](https://boeing.mediaroom.com/2026-01-27-Boeing-Reports-Fourth-Quarter-Results){:target="_blank"}. RTX's figures are from its [results of 25 July 2023](https://www.sec.gov/Archives/edgar/data/101829/000010182923000030/a2023-07x258xkerexhibit991.htm){:target="_blank"}, its [update of 11 September 2023](https://www.sec.gov/Archives/edgar/data/101829/000089882223000025/rtx991-91123.htm){:target="_blank"} and its [report for the third quarter of 2023](https://www.sec.gov/Archives/edgar/data/101829/000010182923000037/rtx-20230930.htm){:target="_blank"}.

**How the series is built:** the share prices are adjusted for splits and leave dividends out. Boeing and RTX report in US dollars per calendar year. Airbus trades in euros, and its line is shown in euros.

**What I did to it:** each set of lines is set to 100 on the last close before the event, which is 8 March 2019 for Boeing and Airbus and 24 July 2023 for RTX. The ratio to the index is the rebased line of Boeing divided by the rebased index, times 100. The Airbus prices are taken on the trading days of New York, with the last price in Paris carried over on days the Paris market was closed. Buybacks and dividends are the cash amounts in the cash flow statement; operating margin is operating income divided by revenue.

**Limits:** the costs of the grounding are not a line of their own in these statements, and the losses of 2020 to 2023 mix the grounding with the pandemic and the problems of other programmes, so the charges I name are Boeing's and RTX's own figures. The price lines leave out dividends, which Boeing stopped in 2020. The reasons I give for the moves of the share prices are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** National Transportation Safety Board, "[Assumptions Used in the Safety Assessment Process and the Effects of Multiple Alerts and Indications on Pilot Performance](https://www.ntsb.gov/investigations/AccidentReports/Reports/ASR1901.pdf){:target="_blank"}" (safety recommendation report ASR-19-01, 19 September 2019), on how MCAS was assessed. Federal Aviation Administration, "[Summary of the FAA's Review of the Boeing 737 MAX](https://www.faa.gov/sites/faa.gov/files/2022-08/737_RTS_Summary.pdf){:target="_blank"}" (18 November 2020), on the changes required before the plane could fly again. US Department of Justice, "[Boeing Charged with 737 Max Fraud Conspiracy and Agrees to Pay over $2.5 Billion](https://www.justice.gov/archives/opa/pr/boeing-charged-737-max-fraud-conspiracy-and-agrees-pay-over-25-billion){:target="_blank"}" (7 January 2021).

{% include ft-charts-script.html %}
