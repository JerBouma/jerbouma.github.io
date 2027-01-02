---
title: "Nigeria's Naira: How It Lost Almost 90% of Its Value"
seo_title: "Nigeria's Naira From 2014 to 2025: Official and Street Rates"
date: 2039-05-17 15:00:00 +0200
last_modified_at: 2039-05-17
permalink: /articles/nigeria-naira
excerpt: "A dollar cost about 160 naira in 2014 and 1,441 at the end of 2025. For most of those years Nigeria held an official rate that few could get, and merging it with the street rate in 2023 cost the naira two thirds of its value."
description: "Nigeria's naira from 2014 to 2025 in data: the oil crash, the half-float of 2016, years of several exchange rates, the unification of June 2023 and inflation of almost 35%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For almost a decade Nigeria had one price for a dollar on paper and another in the street. Closing that gap was the step economists and the IMF had asked for, and shoppers in Lagos paid for it."
cover:
  image: /assets/images/articles/nigeria-naira/cover.jpg
  alt: "Aerial photograph of a large open-air tomato market in Lagos on bare orange ground, with hundreds of red baskets and plastic crates of tomatoes in rows, traders walking between them and a few umbrellas."
  credit: "Aerial view of a busy tomato market in Lagos, photo by Ayorinde Ogundele, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Aerial_view_of_a_busy_tomato_market_in_Lagos_Nigeria.jpg"
  position: "50% 50%"
  creator: "Ayorinde Ogundele"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On Wednesday 14 June 2023 the Central Bank of Nigeria told the banks that all its exchange rate windows were merged into one, where the price of a dollar would be whatever buyers and sellers agreed.[^unify] The day before, a dollar had cost about 460 naira at the official window. Hardly anyone could get one at that price, and importers, students paying fees abroad and families sending money home paid far more to the street traders. Within two weeks a dollar cost about 750 naira at the banks as well.

How did Nigeria end up with two prices for a dollar, and what did it cost to go back to one? It goes back to the fall of the oil price in 2014, after which the central bank chose to ration dollars rather than let the naira find its level. Eight years of rationing ended with a currency worth about a third of what it had been, and with inflation of almost 35%. I follow the naira with its daily price against the dollar from 2014 to 2025, next to the oil price, Nigeria's reserves and monthly inflation.

## Oil Paid for the Naira

Nigeria is Africa's largest oil producer, and crude oil brought in most of the dollars the country earned abroad. Those dollars paid for much of what Nigerians used, from wheat and rice to machines and, oddly for an oil producer, petrol, which had to be imported because the country's own refineries hardly worked. When the price of oil fell, the supply of dollars fell with it:

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2017-12-31")

# the monthly average price of Brent crude oil, in US dollars a barrel
brent = economics.get_commodity_prices(commodity="Crude oil Brent").loc["2012-01":"2016-12"]

# foreign exchange reserves at the end of each year, from millions to billions of dollars
reserves = economics.get_foreign_exchange_reserves(countries="Nigeria") / 1_000
```
{% endcapture %}
{% include ft-chart.html id="ngn-oil" src="/assets/data/article-charts.json" label="Brent crude oil in US dollars a barrel, monthly, 2012 to 2016, and Nigeria's foreign exchange reserves at the end of each year in billions of US dollars, 2010 to 2017" code=code_oil mcp="What was the monthly price of Brent crude oil from January 2012 to December 2016 according to the World Bank, and what were the foreign exchange reserves of Nigeria at the end of each year from 2010 to 2017?" %}

**Between the summer of 2014 and January 2016 the oil price lost almost three quarters.**

The central bank first let the naira slip from about 160 to about 199 per dollar, and then, early in 2015, it stopped. It held that rate for the next 16 months. To make its shrinking reserves last, it sold dollars only for what it saw as essential, and in June 2015 it shut importers of a long list of goods, from rice and cement to toothpicks, out of the official market altogether. They went to the street traders instead, the bureaux de change, where the price of a dollar kept rising.

## The Float of 2016 Went Only Halfway

By the middle of 2016 factories were short of imported parts, and the economy was heading for its first recession in more than two decades. On 15 June the governor, Godwin Emefiele, announced a flexible exchange rate, with banks trading dollars among themselves at market prices from the following Monday. The naira fell straight away:

{% capture code_float %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["USDNGN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2018-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")

# the price of one US dollar in naira at the close of each day
dollar = toolkit.get_historical_data()["Close"].squeeze()

# leave out the few misprinted closes, more than about 15% away from the median of the five days around them
ratio = dollar / dollar.rolling(5, center=True, min_periods=3).median()
dollar = dollar[ratio.between(0.85, 1.18)]
```
{% endcapture %}
{% include ft-chart.html id="ngn-float" src="/assets/data/article-charts.json" label="Price of one US dollar in naira, daily close, January 2014 to December 2018" code=code_float mcp="What was the daily closing price of USDNGN, the US dollar in Nigerian naira, from January 2014 to December 2018, and what was it on 17 and 22 June 2016?" %}

**In its first days on the new market the naira lost almost 30% of its value, and then it stopped moving again.**

The float was real for a few weeks. After that the central bank kept the bank rate a little above 300 naira per dollar and went on deciding who got dollars, so the shortage stayed and the street rate ran off on its own. In February 2017 a dollar cost more than 500 naira in the street, about two thirds more than at the banks.[^rates] In April 2017 the central bank opened a separate window for investors and exporters at a rate closer to the street, which brought some foreign money back.

## Seven Years With Several Prices for a Dollar

That left Nigeria with several exchange rates at once: the central bank's own rate for the government and fuel imports, the investors' window, and the street. A company with the right contacts could buy dollars cheaply and sell them in the street at a profit, which is one reason economists and the IMF kept asking for a single rate. The rate in the investors' window moved in slow steps, with no link to the oil price:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["USDNGN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-07-01", end_date="2023-06-13", benchmark_ticker=None, enforce_source="FinancialModelingPrep")
economics = Economics(start_date="2017-01-01", end_date="2023-12-31")

dollar = toolkit.get_historical_data()["Close"].squeeze()
ratio = dollar / dollar.rolling(5, center=True, min_periods=3).median()
dollar = dollar[ratio.between(0.85, 1.18)]

# from 5 to 11 June 2019 the data shows the central bank's own rate instead of the window's
dollar = dollar.drop(dollar.loc["2019-06-05":"2019-06-11"].index)

# the close of the last trading day of each week
weekly = dollar.groupby(dollar.index.asfreq("W-FRI")).tail(1)

brent = economics.get_commodity_prices(commodity="Crude oil Brent").loc["2017-07":"2023-05"]
```
{% endcapture %}
{% include ft-chart.html id="ngn-rates" src="/assets/data/article-charts.json" label="Naira per US dollar, weekly close, July 2017 to June 2023, and Brent crude oil in US dollars a barrel, monthly, July 2017 to May 2023" code=code_rates mcp="What was the daily closing price of USDNGN from July 2017 to 13 June 2023, and what was the monthly price of Brent crude oil according to the World Bank over the same period?" %}

**When oil passed $120 a barrel in 2022, the naira didn't gain from it.**

In other oil countries the war in Ukraine brought a flood of dollars. In Nigeria, oil output had fallen because of theft from the pipelines in the Niger Delta, and the government sold petrol at home below what it paid for it abroad, so dearer oil also made the petrol subsidy far more expensive. Dollars that companies and airlines had paid for at the official rate were not delivered, and by the time the rationing ended the central bank had a backlog of about $7 billion of unpaid requests.[^backlog] The reserves on paper hardly show the shortage. Those unpaid requests were not taken off them, and by early 2024 the central bank also owed billions of dollars in forward deals that had come due.[^fmdq]

## One Rate, and a Naira Worth a Third

Bola Tinubu was sworn in as president on 29 May 2023 and said in his first speech that the petrol subsidy was gone. Within two days petrol cost about three times as much.[^subsidy] Two weeks later the central bank merged its windows. The dollars to go with the new rate weren't there, and by the end of 2023 the street price of a dollar was about a third above the bank rate again.[^gap] At the end of January 2024 FMDQ, the exchange that publishes the official closing rate, changed how it calculates that rate, and within days the bank rate had caught up with the street:[^fmdq]

{% capture code_unify %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["USDNGN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")
economics = Economics(start_date="2022-01-01", end_date="2025-12-31")

dollar = toolkit.get_historical_data()["Close"].squeeze()
ratio = dollar / dollar.rolling(5, center=True, min_periods=3).median()
dollar = dollar[ratio.between(0.85, 1.18)]
dollar = dollar.drop(dollar.loc["2019-06-05":"2019-06-11"].index)

# the change in consumer prices on the same month a year earlier
inflation = economics.get_inflation_rate(countries="Nigeria", period="monthly")

# the naira from 2014 to 2025, close of the last trading day of each week
weekly = dollar.groupby(dollar.index.asfreq("W-FRI")).tail(1)
```
{% endcapture %}
{% include ft-chart.html id="ngn-unify" src="/assets/data/article-charts.json" label="Naira per US dollar, daily close, 2023 and 2024, consumer price inflation in Nigeria, monthly, 2022 to 2025, and naira per US dollar, weekly close, 2014 to 2025" code=code_unify mcp="What was the daily closing price of USDNGN from January 2014 to 31 December 2025, and what was the monthly inflation rate of Nigeria, the change in consumer prices on a year earlier, from January 2022 to December 2025?" %}

**Eight months after the unification a dollar cost more than three times as many naira as before.**

Dearer petrol and a cheaper naira reached the shops at the same time. Transport costs rose, and food, a large part of what most households spend, followed. Inflation went from about 22% before the two reforms to almost 35% at the end of 2024. From January 2025 the statistics office measured prices with a new index, built on what households bought in 2023 and 2024, so the figures from then on can't be compared one for one with the old ones.[^cpi]

On 31 December 2025 a dollar cost 1,441 naira, a little less than a year earlier, and inflation was 15.2% in December 2025 on the new index. Against the middle of 2014, the naira had lost almost 90% of its value.

## Then and Now: Ethiopia's Float Brought No Price Spiral

A year after Nigeria, Ethiopia took the same step. It had held the birr at an official rate for decades while a parallel market charged about twice as much, and on 29 July 2024, as part of a new IMF loan, the National Bank of Ethiopia let banks trade at freely agreed prices. The birr lost more than half its value within weeks, but prices took a different turn:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="2022-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Nigeria", "Ethiopia"], period="monthly")

def after(ticker, last_old_day, start, length=350):
    """The value of the currency in dollars, 100 on the last day of the old rate, by trading days from the change."""
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")
    close = toolkit.get_historical_data()["Close"].squeeze().dropna()
    ratio = close / close.rolling(5, center=True, min_periods=3).median()
    close = close[ratio.between(0.85, 1.18)]
    base = close.loc[:last_old_day].iloc[-1]
    # day 0 is the last day of the old rate (100), then one value per trading day
    return pd.concat([pd.Series([100.0]), 100 * base / close.loc[start:].iloc[:length]]).reset_index(drop=True)

currency = pd.DataFrame(
    {
        "Naira from June 2023": after("USDNGN", "2023-06-13", "2023-06-14"),
        "Birr from July 2024": after("USDETB", "2024-07-26", "2024-07-29"),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="ngn-then" src="/assets/data/article-charts.json" label="Value of the naira and the birr in US dollars by trading days from Nigeria's unification of June 2023 and Ethiopia's float of July 2024, and consumer price inflation in Nigeria and Ethiopia, monthly, 2022 to 2025" code=code_then mcp="What was the daily closing price of USDNGN from June 2023 to December 2024 and of USDETB from July 2024 to December 2025, and what was the monthly inflation rate of Nigeria and Ethiopia from January 2022 to December 2025?" %}

**A year after the float Ethiopia's inflation was lower than before it, and it was below 10% by December 2025.**

A few months after the float the IMF wrote that the official and parallel rates had largely come together, with little disruption to the wider economy.[^imf] Nigeria's inflation, by contrast, rose by about half in the 18 months after its own change. My reading is that two things explain most of the difference. Ethiopia's central bank kept a tight limit on how fast banks could lend, and much of what the country imported had already been priced at the parallel rate, so the float mostly confirmed prices people were paying anyway. Nigeria did two big things at once, dropping the petrol subsidy and the official rate within a month. The data shows the timing, though, not the cause.

The numbers to watch in a country with more than one price for a dollar are the gap between the official and the street rate, the central bank's unpaid dollar requests and the reserves net of what is already promised. In Ethiopia the official rate reached the parallel rate within weeks. In Nigeria it took a second fall in early 2024 before the two met.

[^unify]: [Nairametrics, "Official: CBN announces unification of all exchange rate windows" (14 June 2023)](https://nairametrics.com/2023/06/14/official-cbn-announces-unification-of-all-exchange-rate-windows/){:target="_blank"}
[^rates]: [Africa Check, "Factsheet: Nigeria's numerous dollar exchange rates"](https://africacheck.org/fact-checks/factsheets/factsheet-nigerias-numerous-dollar-exchange-rates){:target="_blank"}
[^backlog]: [Nairametrics, "CBN: We have cleared all valid FX backlogs" (20 March 2024)](https://nairametrics.com/2024/03/20/cbn-we-have-cleared-all-valid-fx-backlogs/){:target="_blank"}
[^gap]: [Leadership, "Naira suffers fall, loses 96.55% value to dollar" (December 2023)](https://leadership.ng/naira-suffers-fall-loses-96-55-value-to-dollar){:target="_blank"}
[^fmdq]: [Reuters via TimesLive, "Nigeria's naira hits new lows vs dollar on spot, forwards markets" (31 January 2024)](https://www.timeslive.co.za/news/world/2024-01-31-nigerias-naira-hits-new-lows-vs-dollar-on-spot-forwards-markets/){:target="_blank"}
[^subsidy]: [Al Jazeera, "Nigeria fuel subsidy cut and spiralling costs: What to know" (31 May 2023)](https://www.aljazeera.com/news/2023/5/31/nigeria-fuel-subsidy-cut-spiralling-costs-all-you-need-to-know){:target="_blank"}
[^cpi]: [National Bureau of Statistics, highlights of the CPI rebasing result (February 2025)](https://microdata.nigerianstat.gov.ng/index.php/catalog/154/download/1156/Highlights%20of%20CPI%20Rebasing%20Result.pdf){:target="_blank"}
[^imf]: [International Monetary Fund, "Ethiopia: IMF Reaches Staff-Level Agreement on the First Review of the Extended Credit Facility", press release 24/348 (27 September 2024)](https://www.imf.org/en/News/Articles/2024/09/27/pr-24348-ethiopia-imf-reaches-agreement-on-the-first-review-of-the-extended-credit-facility){:target="_blank"}


### Data and method

**Source:** the daily closing price of a US dollar in naira (USDNGN) and in Ethiopian birr (USDETB) comes from FinancialModelingPrep, January 2014 to December 2025 for the naira and January 2023 to December 2025 for the birr. Monthly inflation is the change in consumer prices on the same month a year earlier, as published by the statistics offices of Nigeria and Ethiopia and collected by the International Monetary Fund, 2022 to 2025. The oil price is the World Bank's monthly average for Brent crude oil (Pink Sheet), and the reserves are the World Bank's total reserves including gold (FI.RES.TOTL.CD) at the end of each year.

**How the series is built:** until the middle of 2017 the naira series is the interbank rate, and after that it follows the rate of the investors' and exporters' window, which was a little weaker than the central bank's own rate. The Global Macro Database puts that rate at 306 naira on average in 2018, against 360 in the series. The street rate is in none of the data. Nigeria's inflation from January 2025 is on the new index with 2024 as its base year.

**What I did to it:** the daily series are cleaned of a handful of misprinted closes, such as 28.00 instead of about 280, by leaving out every close more than about 15% away from the median of the five days around it, and of one week in June 2019 in which the data shows the central bank's own rate instead of the window's. The long views use the close of each Friday to keep the charts light. For the comparison of Nigeria and Ethiopia, each currency is set to 100 on the last day of the old rate (13 June 2023 and 26 July 2024) and the value of a unit in dollars is followed for 350 trading days, the days with a closing price in the data. Reserves are divided by 1,000 to show billions.

**Limits:** the data reports the naira's unification from 16 June 2023, two days after the central bank's announcement. Yearly reserves hide the swings within a year and say nothing about dollars the central bank had already promised. The street rates in the text come from press reports and vary by source. The events, the backlog and the forward deals come from the sources in the notes and are not in the data. The reasons given for Ethiopia's lower inflation are my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the exchange rates from FinancialModelingPrep and the oil price, reserves and inflation from the World Bank and the IMF ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Monetary Fund, "[Nigeria: 2024 Article IV Consultation](https://www.imf.org/en/Publications/CR/Issues/2024/05/08/Nigeria-2024-Article-IV-Consultation-Press-Release-Staff-Report-Staff-Statement-and-548726){:target="_blank"}" (Country Report 24/102, May 2024), on the unification and the fuel subsidy. International Monetary Fund, "[The Federal Democratic Republic of Ethiopia: First Review Under the Extended Credit Facility](https://www.imf.org/en/Publications/CR/Issues/2024/11/04/The-Federal-Democratic-Republic-of-Ethiopia-First-Review-Under-the-Extended-Credit-Facility-557019){:target="_blank"}" (Country Report 24/318, November 2024), on the float of the birr.

{% include ft-charts-script.html %}
