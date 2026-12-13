---
title: "Volkswagen's Dieselgate: Shares Lost a Third in Two Days"
seo_title: "Volkswagen Dieselgate: What It Did to the Stock and Profits"
date: 2027-05-04 15:00:00 +0200
last_modified_at: 2027-05-04
permalink: /articles/volkswagen-dieselgate-2015
excerpt: "Volkswagen's preference shares fell 34.7% in the two trading days after the US EPA said on 18 September 2015 that its diesel cars cheated emissions tests. The diesel charges came to €29.0 billion by 2018, yet revenue rose in every year."
description: "Dieselgate in numbers: Volkswagen's shares fell 34.7% in two days in September 2015, diesel charges hit €29.0 billion and the dividend fell to €0.17."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Volkswagen had built software that switched its diesel engines to a clean mode only on the test bench. The bill ran to tens of billions of euros, and people kept buying its cars."
key_points:
  - "Volkswagen's preference shares fell 34.7% in the two trading days after the EPA's notice of 18 September 2015, while the DAX fell 3.5% and BMW 7.5%."
  - "Charges for the diesel issue came to €29.0 billion from 2015 to 2018, about as much as Volkswagen's reported operating income of those four years together, while revenue rose in every year from €202.5 billion in 2014 to €252.6 billion in 2019."
  - "The shares were back above their level of 18 September 2015 on 1 November 2017 and ended 2019 8.5% higher, against 33.6% for the DAX, which includes dividends, and a fall of 14.7% for BMW."
cover:
  image: /assets/images/articles/volkswagen-dieselgate-2015/cover.jpg
  alt: "The red brick power station of the Volkswagen plant in Wolfsburg with four tall chimneys against a clear blue sky, with weeping willows on a grass bank in front."
  credit: "Wolfsburg Volkswagen Plant, Jorge Franganillo, June 2025, CC BY 4.0 (Wikimedia Commons), cropped"
  link: "https://commons.wikimedia.org/wiki/File:Wolfsburg_Volkswagen_Plant.jpg"
  position: "50% 45%"
  creator: "Jorge Franganillo"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

Volkswagen's preference shares closed at €162.40 on Friday 18 September 2015. By the close on Tuesday 22 September they were at €106.00, a fall of 34.7% in two trading days, while the DAX lost 3.5%.

What did the diesel scandal do to Volkswagen? On 18 September the US Environmental Protection Agency (EPA) said Volkswagen had fitted its 2.0-litre diesel cars with software that recognised an emissions test and cleaned up the exhaust only while the test ran. The charges that followed came to €29.0 billion from 2015 to 2018 and turned 2015 into a loss, but Volkswagen kept selling more cars and was back above its old operating profit within two years. Dieselgate was a very large bill, paid by a business that kept earning. I follow Volkswagen through the daily prices of its preference shares against the DAX and BMW from 2014 to 2019, its annual statements for 2010 to 2019, and its own annual reports and the US authorities' releases of those years.

## Two Days Took a Third Off the Shares

The EPA's notice of violation covered roughly 499,000 diesel cars sold in the US since 2008. It came on a Friday afternoon in Washington, after trading in Frankfurt had closed. Volkswagen's preference shares, BMW and the DAX from September to December 2015, all set to 100 on 18 September:

{% capture code_days %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOW3.DE", "BMW.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-09-01", end_date="2015-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# all set to 100 on Friday 18 September 2015, the last close before the EPA notice reached the market
rebased = prices / prices.loc["2015-09-18"] * 100
rebased["Volkswagen divided by the DAX"] = rebased["VOW3.DE"] / rebased["Benchmark"] * 100

first_day = prices["VOW3.DE"].loc["2015-09-21"] / prices["VOW3.DE"].loc["2015-09-18"] - 1
two_days = rebased.loc["2015-09-22"] - 100
lowest = rebased["VOW3.DE"].agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="vw-days" src="/assets/data/article-charts.json" label="Share price of Volkswagen, BMW and the DAX, daily closing prices with 18 September 2015 set to 100, September to December 2015, and Volkswagen divided by the index" code=code_days mcp="What were the daily closing prices of Volkswagen preference shares (VOW3.DE), BMW (BMW.DE) and the DAX (^GDAXI) from 1 September to 31 December 2015, how much did Volkswagen fall on 21 and 22 September 2015 against its close of 18 September, and when did it close lowest?" %}

**Volkswagen's shares lost 18.6% on Monday 21 September and another 19.8% on Tuesday, when the company itself put the number of cars with the software at about 11 million worldwide.** With that statement a US case about half a million cars became a question about its four-cylinder diesel engine, the EA 189, in every market. On 23 September its chief executive, Martin Winterkorn, resigned, and two days later the board appointed Matthias Müller, the head of Porsche, in his place.

BMW, which was not part of the EPA's case, fell 7.5% in those two days, probably because from that week every diesel maker in Europe had to show that its own cars would pass a road test.

Volkswagen's lowest close came on 2 October, 43.1% below 18 September, when BMW and the DAX were both less than 10% down. From there it made up part of the fall, but the others recovered faster: at the end of 2015 Volkswagen was 17.6% below its level before the notice, while BMW was 13.9% above it.

## The Charges Ran to €29 Billion

Volkswagen booked the cost of the diesel issue as special items in its operating result: provisions for buying back and refitting cars, for fines and for legal claims. Its operating income and net income from 2010 to 2019:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOW3.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income"], "2010":"2019"] / 1e9

operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
operating_income_2015_to_2018 = income.loc["Operating Income", "2015":"2018"].sum()
```
{% endcapture %}
{% include ft-chart.html id="vw-income" src="/assets/data/article-charts.json" label="Operating income, net income and revenue of Volkswagen per year in billions of euros, 2010 to 2019" code=code_income mcp="What were the revenue, operating income and net income of Volkswagen (VOW3.DE) in euros in each year from 2010 to 2019, and what was the sum of its operating income from 2015 to 2018?" %}

**Volkswagen went from an operating profit of €12.7 billion in 2014 to an operating loss of €4.1 billion in 2015, after €16.2 billion of diesel charges.** Without those charges and a few smaller ones, the operating result for 2015 would have been €12.8 billion, so the loss came entirely from the scandal. The net loss attributable to shareholders was €1.6 billion. The charges did not stop there: €6.4 billion in 2016, mostly provisions for legal risks, and €3.2 billion in both 2017 and 2018.

Most of that money went to the US, which had less than a twentieth of the cars. On 28 June 2016 it agreed to spend up to $14.7 billion to buy back or fix the 2.0-litre cars and fund cleaner transport, and on 11 January 2017 it agreed to plead guilty to three criminal charges and pay $4.3 billion in criminal and civil penalties. In Europe, where most of the 11 million cars had been sold, they were refitted, mostly with a software update. The €29.0 billion of charges from 2015 to 2018 came to about as much as the reported operating income of those four years together, €30.8 billion.

## Customers Kept Buying

The share price fell on what the scandal would cost, and the cost depended on whether buyers would turn away from the brand, which they did not. Volkswagen delivered 9.93 million vehicles in 2015, 2.0% fewer than in 2014, and a record 10.3 million in 2016. Revenue rose in every year of the decade, from €202.5 billion in 2014 to €252.6 billion in 2019.

So the operating margin, operating income as a share of revenue, fell only for as long as the charges were large. It went from 6.3% in 2014 to minus 1.9% in 2015 and was back at 6.0% in 2017.

Volkswagen did cut the payout to its shareholders, to keep the cash for the bill. The dividend per preference share, by the year in which it was paid:

{% capture code_dividend %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOW3.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

dividends = toolkit.get_historical_data()["Dividends"]["VOW3.DE"]
dividends.index = dividends.index.to_timestamp()

per_year = dividends[dividends > 0].groupby(dividends[dividends > 0].index.year).sum()
```
{% endcapture %}
{% include ft-chart.html id="vw-dividend" src="/assets/data/article-charts.json" label="Dividend per Volkswagen preference share in euros, by the year in which it was paid, 2010 to 2019" code=code_dividend mcp="What dividends per share did Volkswagen preference shares (VOW3.DE) pay in each year from 2010 to 2019?" %}

**The dividend fell from €4.86 per preference share for 2014 to €0.17 for 2015, and was back at €4.86 for 2018, paid in 2019.** In the cash flow statement the dividends paid went from €2.5 billion in 2015 to €0.4 billion in 2016. Going back to €4.86 three years later tells you the board by then saw the rest of the bill as something its earnings could carry.

## The Shares Came Back Before the Bill Was Settled

The last charges of €3.2 billion were still to come in 2018 when the shares had already recovered. Volkswagen, BMW and the DAX from 2014 to the end of 2019, all set to 100 on 18 September 2015, with the years up to 2025 in the second tab:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOW3.DE", "BMW.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.to_timestamp()

# all set to 100 on 18 September 2015, then the last close of each week
rebased = prices / prices.loc["2015-09-18"] * 100
weekly = rebased.loc[:"2019-12-31"].resample("W-FRI").last()
weekly_to_2025 = rebased.resample("W-FRI").last()

back_above_100 = rebased["VOW3.DE"].loc["2015-10-02":][rebased["VOW3.DE"].loc["2015-10-02":] >= 100].index[0]
end_of_each_year = rebased.groupby(rebased.index.year).last() - 100
last_above_100 = rebased["VOW3.DE"][rebased["VOW3.DE"] >= 100].index[-1]

income = toolkit.get_income_statement().loc["VOW3.DE"]
in_2025 = income.loc[["Revenue", "Operating Income"], "2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="vw-years" src="/assets/data/article-charts.json" label="Share price of Volkswagen, BMW and the DAX, weekly closing prices with 18 September 2015 set to 100, January 2014 to December 2019 and January 2014 to December 2025" code=code_years mcp="What were the weekly closing prices of Volkswagen preference shares (VOW3.DE), BMW (BMW.DE) and the DAX (^GDAXI) from January 2014 to 30 December 2025, how far were they above or below their close of 18 September 2015 at the end of each year from 2015 to 2025, on which day did Volkswagen last close at or above its close of 18 September 2015, and what were the revenue and operating income of Volkswagen in 2025?" %}

**Volkswagen's shares closed above their level of 18 September 2015 again on 1 November 2017, and ended 2019 8.5% higher, while BMW was 14.7% lower and the DAX 33.6% higher.** The recovery did not go in a straight line: at the end of 2018 Volkswagen was 14.5% below its level of 18 September 2015 again, about where BMW was, at 17.5% below.

The DAX includes reinvested dividends and the two share prices don't, which flatters the index, so BMW is the fairer comparison. Both companies went through the same years for German car makers: the court ruling of February 2018 that let German cities ban older diesel cars, the new European emissions test that applied to all new cars from September 2018, and the trade dispute between the US and China. On that comparison Volkswagen ended the four years ahead.

My reading is that the market priced the scandal in the first two weeks as a bill with no upper limit, and that the shares came back as Volkswagen put numbers on it and the sales held up, although prices alone can't prove those reasons.

The recovery did not last. The shares last closed above their level of 18 September 2015 on 1 March 2022, and at the end of December 2025 they were 36.2% below it, while BMW was 8.7% above. Volkswagen's revenue for 2025 was €321.9 billion and its operating income €8.9 billion.

## Then and Now: Mitsubishi Motors Sold a Third of Itself to Nissan

On 20 April 2016 Mitsubishi Motors said it had manipulated the fuel economy tests of minicars sold in Japan, about 625,000 cars built since 2013, most of them for Nissan, which had found the gap. As at Volkswagen, a carmaker had cheated the test that customers and regulators relied on, and the buyers had to be compensated. Mitsubishi Motors' shares against the Nikkei 225, and its profit per financial year to 31 March:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["7211.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2017-03-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 19 April 2016, the last close before the admission of 20 April
rebased = prices.loc["2016-04-01":] / prices.loc["2016-04-19"] * 100
lowest = rebased["7211.T"].agg(["min", "idxmin"])
end_of_march_2017 = rebased.loc["2017-03-31"]

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income"]] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="vw-then-now" src="/assets/data/article-charts.json" label="Share price of Mitsubishi Motors and the Nikkei 225, daily closing prices with 19 April 2016 set to 100, April 2016 to March 2017, and operating income and net income of Mitsubishi Motors per financial year to March in billions of yen, 2014 to 2017" code=code_then_now mcp="What were the daily closing prices of Mitsubishi Motors (7211.T) and the Nikkei 225 (^N225) from 1 April 2016 to 31 March 2017, how far below its close of 19 April 2016 did Mitsubishi Motors close at its lowest, and what were its operating income and net income in its financial years to March 2014 to March 2017?" %}

**Mitsubishi Motors' shares lost 15.2% on 20 April and 20.5% the next day, and closed 51.2% below 19 April at their lowest, on 27 April 2016.** On 12 May Nissan agreed to buy 34% of the company in new shares for about ¥237 billion, and the shares rose 16.2% that day. Nissan paid ¥468.52 a share, the average price between 21 April and 11 May, which was 45.8% below the close of 19 April. It completed the purchase on 20 October 2016.

For the year to March 2017 Mitsubishi Motors made an operating income of ¥5.1 billion, against ¥138.4 billion a year earlier, and a net loss of ¥198.5 billion. On 31 March 2017 the shares were still 22.6% below 19 April 2016, while the Nikkei 225 was 12.1% higher.

Both companies cheated a test and had to pay for it, and they differ in what was left after the bill. Volkswagen's largest charge, €16.2 billion in 2015, was about one and a quarter years of its operating income before the scandal, the rest came in smaller amounts over three more years, and its sales kept growing, so it paid from its own cash and cut the dividend. Mitsubishi Motors' net loss of one year was 2.7 times its profit of the year before, and it raised the money by selling a third of the company at a price set while its shares were near their low. After a cheating scandal at a carmaker, I would look at how many years of profit the charges add up to, whether deliveries fall in the months after, and whether the balance sheet lets the company pay without a new owner. These don't tell you what the shares are worth.

I wrote about another company that had to pay a bill of unknown size from a weakened position in [how the 737 MAX grounding left Boeing five years without a profit](/articles/boeing-737-max-grounding).

### Data and method

**Source:** the daily closing prices of Volkswagen's preference shares, BMW and the DAX on Xetra and of Mitsubishi Motors and the Nikkei 225 in Tokyo, Volkswagen's dividends per share, and the annual statements of Volkswagen for 2010 to 2019 and of Mitsubishi Motors for its financial years to March 2014 to March 2017, all from FinancialModelingPrep. For where things stood in December 2025, the prices of Volkswagen, BMW and the DAX run to 30 December 2025, with Volkswagen's revenue and operating income of 2025 from the same source. The notice of violation is from the [EPA's release of 18 September 2015](https://www.epa.gov/archive/epa/newsreleases/epa-california-notify-volkswagen-clean-air-act-violations-carmaker-allegedly-used.html){:target="_blank"}. Volkswagen's own figures come from its annual reports: the [key events](https://annualreport2016.volkswagenag.com/notes/basis-of-presentation/key-events.html){:target="_blank"} (the 11 million vehicles), the [results of operations for 2016](https://annualreport2016.volkswagenag.com/group-management-report/results-of-operations.html){:target="_blank"} (the diesel charges of 2015 and 2016 and the operating result before special items), the diesel charges of [2017](https://annualreport2017.volkswagenag.com/group-management-report/diesel-issue/operating-result.html){:target="_blank"} and [2018](https://annualreport2018.volkswagenag.com/group-management-report/diesel-issue.html){:target="_blank"}, and the [deliveries of 2016](https://annualreport2016.volkswagenag.com/group-management-report/business-development/deliveries.html){:target="_blank"}. The change of chief executive is from [Porsche's release of 25 September 2015](https://newsroom.porsche.com/en/company/matthias-mueller-porsche-volkswagen-ceo-11435.html){:target="_blank"}. The US settlements are from the EPA releases of [28 June 2016](https://19january2017snapshot.epa.gov/enforcement/reference-news-release-volkswagen-spend-147-billion-settle-allegations-cheating_.html){:target="_blank"} and [11 January 2017](https://www.epa.gov/archive/epa/newsreleases/volkswagen-agrees-plead-guilty-pay-43-billion-criminal-and-civil-penalties.html){:target="_blank"}. Mitsubishi Motors' admission is from [Fortune's report of 20 April 2016](https://fortune.com/2016/04/20/mitsubishi-fuel-economy-tests/){:target="_blank"}, the terms of Nissan's purchase from [Nissan's release of 12 May 2016](https://global.nissannews.com/en/releases/160512-02-e){:target="_blank"} and its completion from [Fortune's report of 20 October 2016](https://fortune.com/2016/10/20/nissan-mitsubishi-takeover/){:target="_blank"}.

**How the series is built:** the share prices are in euros and yen, adjusted for splits and without dividends. The DAX is a total return index, which adds the dividends of its members back in; the Nikkei 225 is a price index. Volkswagen reports per calendar year and Mitsubishi Motors per financial year to 31 March.

**What I did to it:** each set of lines is set to 100 on the last close before the event, which is 18 September 2015 for Volkswagen and BMW and 19 April 2016 for Mitsubishi Motors. The ratio to the index is the rebased Volkswagen line divided by the rebased DAX, times 100. The €29.0 billion is the sum of Volkswagen's diesel special items in its operating result for 2015 to 2018, and the operating margin is operating income divided by revenue. Dividends are grouped by the year in which they were paid.

**Limits:** Volkswagen's preference shares are one of its two listed share classes, and the ordinary shares are mostly held by Porsche SE, Lower Saxony and Qatar, so they trade less. The diesel charges are Volkswagen's own figures and not a line in the statements. The reasons I give for the moves of the share prices are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gregory J. Thompson, Daniel K. Carder, Marc C. Besch, Arvind Thiruvengadam and Hemanth K. Kappanna, "[In-Use Emissions Testing of Light-Duty Diesel Vehicles in the United States](https://theicct.org/wp-content/uploads/2021/06/WVU_LDDV_in-use_ICCT_Report_Final_may2014.pdf){:target="_blank"}" (West Virginia University for the International Council on Clean Transportation, 2014), the road tests that first found the gap. Steven R. H. Barrett, Raymond L. Speth, Sebastian D. Eastham and others, "[Impact of the Volkswagen emissions control defeat device on US public health](https://iopscience.iop.org/article/10.1088/1748-9326/10/11/114005){:target="_blank"}" (Environmental Research Letters, 2015). US Environmental Protection Agency, "[Volkswagen Agrees to Plead Guilty, Pay $4.3 Billion in Criminal and Civil Penalties](https://www.epa.gov/archive/epa/newsreleases/volkswagen-agrees-plead-guilty-pay-43-billion-criminal-and-civil-penalties.html){:target="_blank"}" (11 January 2017).

{% include ft-charts-script.html %}
