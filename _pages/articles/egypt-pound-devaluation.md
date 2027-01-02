---
title: "Egypt's Devaluations: The Pound Lost Over 80% in Eight Years"
seo_title: "Egypt's Pound Devaluations of 2016, 2022 and 2024 Explained"
date: 2039-05-03 15:00:00 +0200
last_modified_at: 2039-05-03
permalink: /articles/egypt-pound-devaluation
excerpt: "A dollar cost about 8 Egyptian pounds early in 2016 and 49.5 after the float of March 2024. Inflation passed 30% after the first two rounds, and fell after the third."
description: "Egypt's pound devaluations of 2016, 2022 and 2024 in data: the pound lost over 80% against the dollar, and inflation hit 33% and 38% before falling after 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Three times in eight years Egypt ran short of dollars and had to let its pound go. Each time shoppers in Cairo paid for it, but not in the same way."
cover:
  image: /assets/images/articles/egypt-pound-devaluation/cover.jpg
  alt: "A man in a long robe walks past a brightly lit fruit stall at night in Cairo, with oranges, apples and melons stacked in crates and bunches of bananas hanging from the roof."
  credit: "Cairo Fruit, a fruit stand in the Mohandeseen neighbourhood of Cairo, photo by Mark Fischer, CC BY-SA 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Cairo_Fruit_(33612956184).jpg"
  position: "50% 55%"
  creator: "Mark Fischer"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

On Thursday 3 November 2016 the Central Bank of Egypt stopped defending the pound. A dollar had cost just under 9 pounds at the banks the day before, but for months few people could actually get one at that price, and importers paid far more for them on the black market. That morning the central bank let banks trade at whatever price they agreed on and raised its interest rates by 3 percentage points.[^float] Within a week a dollar cost almost 18 pounds.

What does a devaluation do to the prices people pay, and why did prices react so differently the third time? After the floats of 2016 and 2022, inflation passed 30% within a year. After the float of March 2024 it started to come down, although prices kept rising quickly for another year. I follow the pound with its daily exchange rate against the dollar from 2015 to 2025, next to Egypt's monthly inflation and the World Bank's figures for its reserves.

## A Fixed Pound With Too Few Dollars

The trouble goes back to the revolution of January 2011, when protests in Tahrir Square forced President Hosni Mubarak out after 30 years. Tourists stayed away during the unrest that followed, and foreign investors pulled their money out. The central bank used its dollars to keep the pound close to where it had been, and the reserves it needed for that went fast:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2016-12-31")

# foreign exchange reserves at the end of each year, from millions to billions of dollars
reserves = economics.get_foreign_exchange_reserves(countries="Egypt") / 1_000
```
{% endcapture %}
{% include ft-chart.html id="egv-reserves" src="/assets/data/article-charts.json" label="Foreign exchange reserves of Egypt at the end of each year in billions of US dollars, 2005 to 2016" code=code_reserves mcp="What were the foreign exchange reserves of Egypt at the end of each year from 2005 to 2016 according to the World Bank?" %}

**Egypt's reserves halved in the year of the revolution and stayed at that level for five years.**

With so few dollars left, the banks could no longer sell them to everyone who asked, and many companies went to the black market instead, where the price of a dollar kept rising. In March 2016 the central bank lowered the official rate to 8.88 pounds per dollar, but the street rate kept running ahead of it.

## The Float of November 2016 Halved the Pound

The float was the condition for a loan. Egypt had asked the International Monetary Fund for help in the summer of 2016, and the Fund wanted a currency that could find its own level, higher fuel prices and a new tax before it would lend. Eight days after the float the IMF approved a loan of about $12 billion over three years, with lower fuel subsidies and a value-added tax as part of the deal.[^imf] The pound fell fast:

{% capture code_float %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["USDEGP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2017-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")

# the price of one US dollar in Egyptian pounds at the close of each day
dollar = toolkit.get_historical_data()["Close"]
```
{% endcapture %}
{% include ft-chart.html id="egv-float" src="/assets/data/article-charts.json" label="Price of one US dollar in Egyptian pounds, daily close, January 2015 to December 2017" code=code_float mcp="What was the daily closing price of USDEGP, the US dollar in Egyptian pounds, from January 2015 to December 2017, and what was it on 2 and 3 November 2016?" %}

**Seven weeks after the float a dollar cost more than twice as many pounds as before.**

The pound then won back part of the fall and moved between about 16 and 19 per dollar through 2017. The black market lost its point, because banks now sold dollars at about the street price. Foreign investors came back too, drawn by the high interest rates on Egyptian treasury bills, and their money helped rebuild the reserves.

## Prices Followed Within a Year

For a country that buys a large part of its wheat, cooking oil and fuel abroad, a pound worth half as much means dearer bread and dearer transport, and it doesn't take long. Prices had an extra push in the same months from the new value-added tax, which took the place of the old sales tax in the autumn of 2016, and from higher fuel prices. Inflation took off:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2019-12-31")

# the change in consumer prices on the same month a year earlier
inflation = economics.get_inflation_rate(countries="Egypt", period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="egv-prices" src="/assets/data/article-charts.json" label="Consumer price inflation in Egypt, monthly, January 2015 to December 2019" code=code_prices mcp="What was the monthly inflation rate of Egypt, the change in consumer prices on a year earlier, in each month from January 2015 to December 2019?" %}

**Inflation rose from about 14% before the float to 33% in the summer of 2017.**

A family that spent most of its income on food felt it straight away. Even so, it turned out to be a one-off jump in the price level, and no spiral followed. Once the pound had found a level and the central bank kept its rates high, inflation fell back as quickly as it had risen, and it was below 10% by the middle of 2019.

## The War in Ukraine Took the Money Back Out

The foreign money that had come in through treasury bills could leave just as fast, and in 2022 it did. When Russia invaded Ukraine in February 2022, investors sold their emerging market bonds, and Egypt, the world's largest importer of wheat, most of it from Russia and Ukraine, looked more exposed than most. Foreign investors pulled billions of dollars out of Egyptian treasury bills within weeks, and on 21 March the central bank let the pound fall by about 14%.[^war] It let it fall again in October, when it promised a flexible exchange rate and agreed a new loan of $3 billion with the IMF, and once more in January 2023. The pound went down in three steps:

{% capture code_war %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["USDEGP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2023-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")
economics = Economics(start_date="2021-01-01", end_date="2023-12-31")

dollar = toolkit.get_historical_data()["Close"]
inflation = economics.get_inflation_rate(countries="Egypt", period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="egv-war" src="/assets/data/article-charts.json" label="Egyptian pounds per US dollar, daily close, and consumer price inflation in Egypt, monthly, January 2021 to December 2023" code=code_war mcp="What was the daily closing price of USDEGP from January 2021 to December 2023, and what was the monthly inflation rate of Egypt over the same months?" %}

**In less than a year the pound lost about half of its value against the dollar.**

This time the central bank stopped after January 2023 and held the official rate at about 31 pounds for the rest of the year. The dollars to go with it weren't there, so the black market came back, and by the end of January 2024 a dollar cost more than 70 pounds in the street.[^black] Inflation climbed to almost 38% in September 2023, higher than after the float of 2016.

## Then and Now: Inflation Fell After the Float of 2024

The way out came from the Gulf. On 23 February 2024 Egypt signed a deal with ADQ, a state investment fund of Abu Dhabi, to develop Ras El-Hekma, a stretch of coast on the Mediterranean, worth $35 billion in payments and converted deposits.[^adq] Two weeks later, on 6 March, the central bank raised its rates sharply and let the pound float again, and the IMF agreed to a larger loan.[^float24] A dollar went from about 31 to 49.5 pounds in a day. Prices took the opposite turn from 2016:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["USDEGP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")
economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

dollar = toolkit.get_historical_data()["Close"]
inflation = economics.get_inflation_rate(countries="Egypt", period="monthly")["Egypt"]
inflation.index = inflation.index.astype(str)

# inflation by months from each float (0 = November 2016 and March 2024), from one month before to 21 after
after = pd.DataFrame(
    {
        "2016": inflation.reindex(pd.period_range("2016-10", periods=23, freq="M").astype(str)).to_numpy(),
        "2024": inflation.reindex(pd.period_range("2024-02", periods=23, freq="M").astype(str)).to_numpy(),
    },
    index=range(-1, 22),
)

# the pound on the last trading day of each week, to 31 December 2025
weekly = dollar.groupby(dollar.index.asfreq("W-FRI")).tail(1)
```
{% endcapture %}
{% include ft-chart.html id="egv-then" src="/assets/data/article-charts.json" label="Inflation in Egypt by months after the floats of November 2016 and March 2024, to December 2025, and Egyptian pounds per US dollar, weekly close, 2015 to 2025" code=code_then mcp="What was the monthly inflation rate of Egypt in each month from October 2016 to August 2018 and from February 2024 to December 2025, and what was the daily closing price of USDEGP from January 2015 to 31 December 2025?" %}

**Eight months after the float of 2024 inflation was about 26%, ten points lower than the month before it, while in 2017 it had more than doubled.**

Prices were still rising by about a quarter a year, so the float of 2024 brought no relief in the shops. But there were three differences with 2016. For more than a year before the float many importers could only get dollars in the street, so much of what they brought in was already priced at the street rate. After the float the official rate settled at about 50, well below the more than 70 the black market had charged in January. And in 2016 the float came together with a new tax and higher fuel prices. My reading is that these explain most of the gap between the two episodes, but the data shows the timing, not the cause. Part of the fall in 2025 is also simple arithmetic: once February 2024 dropped out of the comparison with a year earlier, yearly inflation halved in one month.

On 31 December 2025 a dollar cost 47.65 pounds, a little less than on the day of the float in March 2024, and inflation was 12.3% in December 2025. Against the start of 2016, the pound had lost more than four fifths of its value.

The numbers to watch in a country with a fixed exchange rate are its reserves, how much of its debt foreign investors hold for a few months at a time, and how far the street rate has run from the official one. In Egypt each of the three rounds started with the reserves running low and the street rate pulling away.

[^float]: [Euromoney, "Egypt's central bank floats pound" (2 December 2016)](https://www.euromoney.com/article/b12kq66sw1q0db/egypts-central-bank-floats-pound){:target="_blank"}
[^imf]: [International Monetary Fund, "IMF Executive Board Approves US$12 billion Extended Arrangement Under the Extended Fund Facility for Egypt", press release 16/501 (11 November 2016)](https://www.imf.org/en/News/Articles/2016/11/11/PR16501-Egypt-Executive-Board-Approves-12-billion-Extended-Arrangement){:target="_blank"}
[^war]: [Al Jazeera, "Egyptian pound drops as Ukraine war prompts dollar flight" (21 March 2022)](https://www.aljazeera.com/news/2022/3/21/egyptian-pound-drops-after-ukraine-war-prompts-dollar-flight){:target="_blank"}
[^black]: [Egyptian Streets, "Egypt's Black Market Dollar Value Reaches Historical High, Exceeding 70 EGP" (30 January 2024)](https://egyptianstreets.com/2024/01/30/egypts-black-market-dollar-value-reaches-historical-high-exceeding-70-egp/){:target="_blank"}
[^adq]: [Abu Dhabi Media Office, "ADQ-led consortium to invest USD35bn in Egypt" (23 February 2024)](https://www.mediaoffice.abudhabi/en/economy/adq-led-consortium-to-invest-usd35bn-in-egypt/){:target="_blank"}
[^float24]: [Al Jazeera, "Egypt strikes expanded $8bn deal with the IMF" (6 March 2024)](https://www.aljazeera.com/news/2024/3/6/egypt-strikes-expanded-8-billion-deal-with-the-imf){:target="_blank"}


### Data and method

**Source:** the daily closing price of a US dollar in Egyptian pounds (USDEGP) comes from FinancialModelingPrep, January 2015 to December 2025. Egypt's monthly inflation is the change in urban consumer prices on the same month a year earlier, as published by the national statistics office (CAPMAS) and collected by the International Monetary Fund, 2015 to 2025. Reserves at the end of each year are the World Bank's total reserves including gold (FI.RES.TOTL.CD), 2005 to 2016.

**How the series is built:** the exchange rate is the official market rate, the price at which banks traded; the black-market rate is not in the data. Reserves include gold and are in millions of US dollars, at the end of each calendar year.

**What I did to it:** reserves are divided by 1,000 to show billions. For the comparison of the two floats, month 0 is the month of each float (November 2016 and March 2024), and the two lines run from the month before it to 21 months after, to August 2018 and December 2025. The long view of the pound uses the close of each Friday to keep the chart light.

**Limits:** yearly reserves hide the swings within a year, and the World Bank counts reserves a little differently from the central bank's own net international reserves. Monthly inflation compares with the same month a year earlier, so a one-off jump in prices stays in the figure for twelve months and then drops out. The black-market rates in the text come from press reports and vary by source. The events of the float, the loans and the Ras El-Hekma deal come from the sources in the notes and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the exchange rate from FinancialModelingPrep and Egypt's inflation and reserves from the IMF and the World Bank ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Monetary Fund, "[Arab Republic of Egypt: Request for Extended Arrangement Under the Extended Fund Facility](https://www.imf.org/en/Publications/CR/Issues/2017/01/18/Arab-Republic-of-Egypt-Request-for-Extended-Arrangement-Under-the-Extended-Fund-Facility-44534){:target="_blank"}" (Country Report 17/17, January 2017), the staff report behind the loan of 2016. International Monetary Fund, "[Arab Republic of Egypt: Request for Extended Arrangement Under the Extended Fund Facility](https://www.imf.org/en/Publications/CR/Issues/2023/01/06/Arab-Republic-of-Egypt-Request-for-Extended-Arrangement-Under-the-Extended-Fund-Facility-527849){:target="_blank"}" (Country Report 23/2, January 2023), on the programme of December 2022 and the move to a flexible exchange rate.

{% include ft-charts-script.html %}
